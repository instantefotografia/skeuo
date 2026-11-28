"""Integration tests using a real loopback HTTP server; no external network."""
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

SCRIPT = Path(__file__).with_name('collect_sources.py')


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.state_dir = self.root / 'private'
        self.catalog = self.root / 'sources.json'
        self.requests = []
        self.body = b'first evidence'
        self.status = 200
        self.conditional = False
        self.drop_connection = False
        self.delay = 0
        self.active = 0
        self.peak_active = 0
        self.lock = threading.Lock()
        owner = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                import time
                with owner.lock:
                    owner.active += 1
                    owner.peak_active = max(owner.peak_active, owner.active)
                time.sleep(owner.delay)
                with owner.lock:
                    owner.active -= 1
                owner.requests.append((self.path, dict(self.headers)))
                if owner.drop_connection:
                    self.close_connection = True
                    return
                status = owner.status
                if owner.conditional and self.headers.get('If-None-Match') == '"v1"':
                    status = 304
                self.send_response(status)
                self.send_header('ETag', '"v1"')
                self.send_header('Last-Modified', 'Wed, 01 Jan 2025 00:00:00 GMT')
                self.end_headers()
                if status != 304:
                    self.wfile.write(owner.body)

            def log_message(self, format, *args):
                pass

        self.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.base = 'http://127.0.0.1:%s' % self.server.server_port

    def collect(self, paths=('/a',), state_dir=None):
        entries = [dict(id=str(i), theme='test', name='source', url=self.base + path,
                        evidence_type='primary', method='http', frequency='daily')
                   for i, path in enumerate(paths)]
        self.catalog.write_text(json.dumps(entries))
        return subprocess.run([sys.executable, str(SCRIPT), '--catalog', str(self.catalog),
                               '--state-dir', str(state_dir or self.state_dir)],
                              text=True, capture_output=True, timeout=10)

    def state(self):
        return json.loads((self.state_dir / 'state.json').read_text())

    def test_identical_second_fetch_adds_no_evidence(self):
        self.assertEqual(self.collect().returncode, 0)
        result = self.collect()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['new'], [])
        self.assertEqual(len(list((self.state_dir / 'raw').iterdir())), 1)

    def test_conditional_get_preserves_evidence_on_304(self):
        self.assertEqual(self.collect().returncode, 0)
        before = self.state()
        self.conditional = True
        result = self.collect()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.requests[-1][1].get('If-None-Match'), '"v1"')
        self.assertEqual(self.requests[-1][1].get('If-Modified-Since'),
                         'Wed, 01 Jan 2025 00:00:00 GMT')
        self.assertEqual(json.loads(result.stdout)['new'], [])
        self.assertEqual(self.state(), before)

    def test_canonical_url_is_fetched_only_once(self):
        result = self.collect(('/a#first', '/a#second', '/a'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.requests), 1)
        self.assertEqual(list(self.state()['urls']), [self.base + '/a'])

    def test_content_duplicates_share_one_raw_response(self):
        result = self.collect(('/a', '/b'))
        self.assertEqual(result.returncode, 0, result.stderr)
        run = json.loads(result.stdout)
        self.assertEqual(len(run['new']), 1)
        self.assertEqual(run['results'][1]['status'], 'duplicate')
        records = self.state()['urls']
        self.assertEqual(records[self.base + '/a']['raw'], records[self.base + '/b']['raw'])
        self.assertEqual(len(list((self.state_dir / 'raw').iterdir())), 1)

    def test_http_failure_preserves_last_good_evidence(self):
        self.assertEqual(self.collect().returncode, 0)
        before = self.state()
        self.status = 503
        self.body = b'error page, not evidence'
        result = self.collect()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertTrue(result.stdout.strip(), 'HTTP failures must produce a run record')
        run = json.loads(result.stdout)
        self.assertEqual(len(run['errors']), 1)
        self.assertEqual(run['errors'][0]['status'], 503)
        self.assertEqual(run['new'], [])
        self.assertEqual(self.state(), before)
        raw = next(iter(before['urls'].values()))['raw']
        self.assertEqual((self.state_dir / raw).read_bytes(), b'first evidence')
        self.assertEqual(len(list((self.state_dir / 'runs').iterdir())), 2)

    def test_interrupted_state_replace_keeps_valid_previous_state(self):
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location('collector', SCRIPT)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(self.collect().returncode, 0)
        before = (self.state_dir / 'state.json').read_bytes()
        self.body = b'changed evidence'
        import os
        original = os.replace

        def interrupted(src, dst):
            if Path(dst).name == 'state.json':
                raise PermissionError('simulated interruption')
            return original(src, dst)

        with patch('os.replace', side_effect=interrupted):
            with self.assertRaises(PermissionError):
                module.collect(self.catalog, self.state_dir)
        self.assertEqual((self.state_dir / 'state.json').read_bytes(), before)
        self.assertFalse(list(self.state_dir.rglob('*.tmp')))

    def test_private_state_permissions(self):
        self.assertEqual(self.collect().returncode, 0)
        self.assertEqual(self.state_dir.stat().st_mode & 0o777, 0o700)
        for path in self.state_dir.rglob('*'):
            expected = 0o700 if path.is_dir() else 0o600
            self.assertEqual(path.stat().st_mode & 0o777, expected, str(path))

    def test_state_inside_repository_is_rejected_before_writes(self):
        fake_repo = self.root / 'repo'
        (fake_repo / '.git').mkdir(parents=True)
        (fake_repo / 'tools').mkdir()
        script = fake_repo / 'tools' / SCRIPT.name
        script.write_bytes(SCRIPT.read_bytes())
        self.catalog.write_text('[]')
        target = fake_repo / 'private'
        result = subprocess.run([sys.executable, str(script), '--catalog', str(self.catalog),
                                 '--state-dir', str(target)], text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('outside', result.stderr)
        self.assertFalse(target.exists())

    def test_previously_seen_content_is_not_new_after_a_change(self):
        self.assertEqual(self.collect().returncode, 0)
        self.body = b'second evidence'
        self.assertEqual(len(json.loads(self.collect().stdout)['new']), 1)
        self.body = b'first evidence'
        result = self.collect()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['new'], [])

    def test_non_http_source_is_rejected_without_reading_it(self):
        secret = self.root / 'secret.txt'
        secret.write_text('not a web source')
        self.catalog.write_text(json.dumps([{'url': secret.as_uri()}]))
        result = subprocess.run([sys.executable, str(SCRIPT), '--catalog', str(self.catalog),
                                 '--state-dir', str(self.state_dir)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(result.stdout.strip(), 'invalid sources need a run error')
        run = json.loads(result.stdout)
        self.assertEqual(run['new'], [])
        self.assertEqual(len(run['errors']), 1)
        self.assertFalse(list((self.state_dir / 'raw').iterdir()))

    def test_fetches_concurrently_with_no_more_than_six_workers(self):
        self.delay = 0.15
        result = self.collect(tuple('/source%d' % i for i in range(10)))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertGreater(self.peak_active, 1)
        self.assertLessEqual(self.peak_active, 6)
        self.assertEqual(len(self.requests), 10)

    def test_summary_counters_cover_every_catalogue_entry(self):
        paths = ('/a#one', '/a#two', '/b')
        first = json.loads(self.collect(paths).stdout)
        self.assertIn('summary', first)
        self.assertEqual(first['summary'], {'catalog_entries': 3, 'requested': 2,
                         'url_duplicates': 1, 'new': 1, 'unchanged': 0,
                         'content_duplicates': 1, 'failed': 0})
        second = json.loads(self.collect(paths).stdout)
        self.assertEqual(second['summary']['unchanged'], 2)
        self.assertEqual(second['summary']['new'], 0)
        self.status = 503
        third = json.loads(self.collect(paths).stdout)
        self.assertEqual(third['summary']['failed'], 2)
        self.assertEqual(third['summary']['unchanged'], 0)

    def test_connection_failure_is_recorded_without_losing_evidence(self):
        self.assertEqual(self.collect().returncode, 0)
        before = self.state()
        self.drop_connection = True
        result = self.collect()
        self.assertEqual(result.returncode, 1)
        self.assertTrue(result.stdout.strip(), 'connection failure must not abort the run')
        run = json.loads(result.stdout)
        self.assertEqual(run['summary']['failed'], 1)
        self.assertEqual(self.state(), before)

    def test_first_fetch_saves_raw_evidence_and_run(self):
        result = self.collect()
        self.assertEqual(result.returncode, 0, result.stderr)
        run = json.loads(result.stdout)
        self.assertEqual(len(run['new']), 1)
        record = self.state()['urls'][self.base + '/a']
        self.assertEqual(record['sha256'], hashlib.sha256(self.body).hexdigest())
        self.assertEqual((self.state_dir / record['raw']).read_bytes(), self.body)
        self.assertEqual(len(list((self.state_dir / 'runs').glob('*.json'))), 1)
        self.assertEqual(record['etag'], '"v1"')
        self.assertEqual(record['last_modified'], 'Wed, 01 Jan 2025 00:00:00 GMT')


if __name__ == '__main__':
    unittest.main()
