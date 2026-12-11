A Trail of Bits publicou a 10 de dezembro um alerta sobre vulnerabilidades no orjson, uma biblioteca Python para ler e escrever JSON.[23]
Segundo o alerta, coassinado por um investigador da OpenAI, a Trail of Bits e a OpenAI encontraram falhas de forma independente e demonstraram, nos seus testes, execução de código ao serializar dados não fiáveis, ou seja, ao convertê-los em JSON.[23]

O risco também existe na leitura. O registo CVE-2026-111182 descreve uma falha na cache de nomes de campos: uma colisão de hashes pode fazer o programa atribuir um valor ao campo errado.[32]
Num serviço que use esses campos para decidir permissões, isso pode permitir contornar o controlo de acesso, mesmo que o serviço verifique a assinatura dos dados.[32]
Isto não significa que todas as aplicações que importam orjson fiquem expostas ao mesmo ataque.

O registo abrange as versões 2.0.10 a 3.13.0 para essa falha específica; a partir do orjson 3.11.0, as compilações próprias para CPython sem GIL não usam a cache afetada.[32]
Os investigadores dizem não conhecer provas de exploração fora dos testes.[32]

Numa consulta feita pela Skeuo a 11 de dezembro, às 09:03 (hora de Lisboa), o PyPI ainda indicava 3.13.0 como versão atual.[31]
O alerta dos investigadores identifica essa versão como afetada e diz não existir uma versão corrigida publicada pelo projeto original.[23]

Se manténs uma aplicação que usa a biblioteca, a recomendação da Trail of Bits é avaliar a migração para o módulo `json` do Python ou para `pydantic_core`, considerando as diferenças de API e desempenho.[23]
Convém verificar também as dependências indiretas.[23]
Para quem precisa de uma solução transitória, a empresa criou o **meteorjson**, um fork com correções e manutenção prometida até **31 de maio de 2027**.[23][24]
A empresa não garante manutenção depois dessa data.[23]

A Skeuo não reproduziu as vulnerabilidades nem testou a migração. O alerta justifica rever as dependências, não substituir a biblioteca automaticamente em produção.

## Hermes 1.0.2 volta a incluir os pacotes desktop

O Hermes Agent 1.0.2 foi publicado no GitHub a 11 de dezembro, às 08:05 UTC, embora as notas estejam datadas de 10 de dezembro.[26]
Segundo essas notas, a versão repõe os pacotes desktop de macOS, Windows e Linux que ficaram de fora da 1.0.1, mantendo as versões para CLI, Docker e Microsoft Store.[26]

As correções anunciadas incluem a eliminação de cintilação e saltos no scroll ao mudar de conversa, além de ajustes à importação de backups.[26]
A publicação avançou com exceções aprovadas para os testes de aceitação e de atualização: as notas registam problemas do ambiente de testes, timeouts e verificações ainda sob investigação.[26]
Isto não equivale a ter passado todos os testes sem falhas. A Skeuo também não verificou os instaladores.

## sqlite-utils 4.3 grava alterações para as repetir

A versão 4.3 do sqlite-utils saiu a 10 de dezembro.[27]
Com a opção `--record`, comandos como criar uma tabela ou acrescentar uma coluna passam a escrever a alteração num ficheiro `migrations.py`, em vez de a aplicar imediatamente.[27]
Podes escolher outro ficheiro com `--record-to`.[27]
O objetivo é poderes repetir essas alterações noutras cópias da base de dados.[28]

Há também `migrate --dry-run`, que executa as migrações pendentes numa transação e depois a reverte, para verificar se são aplicáveis.[27]
Atenção à compatibilidade: esta versão deixa de suportar Python 3.10 e passa a listar Python 3.15 como suportado.[27]
A Skeuo não fez testes práticos.

## Sources

[23] https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson

[24] https://raw.githubusercontent.com/trailofbits/meteorjson/main/README.md

[26] https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.2

[27] https://api.github.com/repos/simonw/sqlite-utils/releases/tags/4.3

[28] https://simonwillison.net/2026/Dec/10/sqlite-utils

[31] https://pypi.org/pypi/orjson/json

[32] https://cveawg.mitre.org/api/cve/CVE-2026-111182
