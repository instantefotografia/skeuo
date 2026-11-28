"""Fetch source evidence as bytes only; never execute or publish it.

Run one collector at a time against a private state directory outside Git.
Catalogue method/frequency are descriptive; this command fetches every URL.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
from http.client import HTTPException
import json
import os
import tempfile
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request
import uuid


def atomic_write(path, data):
    """Replace only a complete, fsynced file on the same filesystem."""
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix='.tmp')
    try:
        with os.fdopen(fd, 'wb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def fetch(item):
    """Workers only fetch; evidence/state mutations remain on the main thread."""
    url, previous = item
    headers = {'User-Agent': 'SkeuoSourceCollector/1.0'}
    if previous.get('etag'):
        headers['If-None-Match'] = previous['etag']
    if previous.get('last_modified'):
        headers['If-Modified-Since'] = previous['last_modified']
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as response:
            return url, response.read(), dict(response.headers), None
    except urllib.error.HTTPError as error:
        status = error.code
        message = str(error)
        error.close()
        if status == 304 and previous:
            return url, None, {}, None
        return url, None, {}, {'url': url, 'status': status, 'error': message}
    except (OSError, urllib.error.URLError, HTTPException) as error:
        return url, None, {}, {'url': url, 'error': str(error)}


def collect(catalog, state_dir):
    state_dir = state_dir.resolve()
    repositories = {parent for origin in (Path(__file__).resolve(), catalog.resolve(), state_dir)
                    for parent in (origin, *origin.parents) if (parent / '.git').exists()}
    if any(state_dir.is_relative_to(repo) for repo in repositories):
        raise ValueError('--state-dir must be outside a repository')
    state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    state_dir.chmod(0o700)
    for name in ('raw', 'runs'):
        (state_dir / name).mkdir(mode=0o700, exist_ok=True)
        (state_dir / name).chmod(0o700)
    state_path = state_dir / 'state.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {'urls': {}}
    known = {path.stem for path in (state_dir / 'raw').glob('*.bin')}
    run = {'id': uuid.uuid4().hex, 'at': datetime.now(timezone.utc).isoformat(),
           'new': [], 'results': [], 'errors': []}
    seen = set()
    pending = []
    entries = json.loads(catalog.read_text())
    url_duplicates = 0
    for source in entries:
        parts = urllib.parse.urlsplit(source['url'])
        if parts.scheme.lower() not in ('http', 'https') or not parts.hostname:
            run['errors'].append({'url': source['url'], 'error': 'Only HTTP(S) URLs are supported'})
            continue
        host = (parts.hostname or '').lower()
        port = parts.port
        if port and not ((parts.scheme.lower() == 'http' and port == 80) or
                         (parts.scheme.lower() == 'https' and port == 443)):
            host += ':' + str(port)
        url = urllib.parse.urlunsplit((parts.scheme.lower(), host, parts.path or '/', parts.query, ''))
        if url not in seen:
            seen.add(url)
            pending.append((url, state['urls'].get(url, {})))
        else:
            url_duplicates += 1
    with ThreadPoolExecutor(max_workers=6) as executor:
        for url, body, headers, error in executor.map(fetch, pending):
            if error:
                run['errors'].append(error)
                continue
            if body is None:
                run['results'].append({'url': url, 'status': 'unchanged'})
                continue
            previous = state['urls'].get(url, {})
            digest = hashlib.sha256(body).hexdigest()
            raw = 'raw/' + digest + '.bin'
            if not (state_dir / raw).exists():
                atomic_write(state_dir / raw, body)
            # HTTP headers are case insensitive, even when a server uses lowercase.
            headers = {name.lower(): value for name, value in headers.items()}
            state['urls'][url] = {'sha256': digest, 'raw': raw,
                                  'etag': headers.get('etag'),
                                  'last_modified': headers.get('last-modified')}
            is_new = digest not in known
            if is_new:
                run['new'].append({'url': url, 'sha256': digest, 'raw': raw})
                known.add(digest)
            status = 'new' if is_new else ('unchanged' if previous.get('sha256') == digest else 'duplicate')
            run['results'].append({'url': url, 'status': status})
    run['summary'] = {
        'catalog_entries': len(entries), 'requested': len(pending),
        'url_duplicates': url_duplicates, 'new': len(run['new']),
        'unchanged': sum(item['status'] == 'unchanged' for item in run['results']),
        'content_duplicates': sum(item['status'] == 'duplicate' for item in run['results']),
        'failed': len(run['errors']),
    }
    atomic_write(state_dir / 'state.json', json.dumps(state, indent=2).encode())
    atomic_write(state_dir / 'runs' / (run['id'] + '.json'), json.dumps(run, indent=2).encode())
    return run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, required=True)
    parser.add_argument('--state-dir', type=Path, required=True)
    args = parser.parse_args()
    run = collect(args.catalog, args.state_dir)
    print(json.dumps(run))
    raise SystemExit(1 if run['errors'] else 0)


if __name__ == '__main__':
    main()
