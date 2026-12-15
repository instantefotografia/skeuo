# Operação editorial da Skeuo

Este documento complementa o plano editorial do README. O README continua a definir temas, voz, autoridade editorial e ordem das verificações. O catálogo de recolha é `sources.json`.

## Recolha e estado

Cada fonte tem tema, nome, URL, tipo de evidência, método e frequência. O catálogo inclui fontes primárias, análise independente e sinais da comunidade. Uma alteração numa página é apenas um sinal para investigar: não prova que exista uma notícia nova.

`tools/collect_sources.py` recolhe o catálogo e guarda o estado fora do repositório. Deduplica URLs e conteúdo, conserva respostas anteriores e usa validadores HTTP quando disponíveis. As falhas de recolha não substituem a última evidência válida. O estado de recolha não equivale a uma decisão editorial nem a uma publicação.

Exemplo, com caminhos definidos pelo ambiente:

```sh
python tools/collect_sources.py --catalog sources.json --state-dir /caminho/privado/recolha-skeuo
```

Antes de voltar a escrever sobre uma história, consultar também o arquivo publicado, os artigos em preparação e o registo privado de decisões. Registar URL canónico, hash do conteúdo, data da notícia, momento da consulta, decisão editorial e artigo em que foi usada. Só marcar uma peça como publicada depois de verificar GitHub e a versão pública. Reprocessar uma recolha não deve produzir outro artigo sobre a mesma novidade.

## Escrever e rever

1. Confirmar a data local em `Europe/Lisbon`. A estreia usa os 30 dias anteriores; as edições seguintes procuram novidades desde a última execução verificada, com uma pequena sobreposição para atrasos de publicação.
2. Ler a fonte original, não apenas o resultado de pesquisa. Guardar evidência privada para as alegações selecionadas. Separar data do acontecimento, data da publicação e momento da consulta.
3. Escrever o artigo, título e resumo. Usar as categorias e tags reconhecidas pelo site. Estimar o tempo de leitura a partir do texto, com uma referência de 200 palavras por minuto e mínimo de um minuto.
4. Rever o texto e o copy com Claude Code CLI e o modelo literal `claude-opus-5-5`, sem ferramentas. Manter o rascunho e o resultado da revisão para comparação. Aplicar Humanizer sem inventar uma voz ou experiência pessoal.
5. Verificar novamente as alegações, incluindo alterações sugeridas pelo revisor. O revisor não é fonte factual. Não substituir silenciosamente o modelo se estiver indisponível: comunicar o bloqueio.
6. Validar `reports.json`: slugs únicos, ficheiros presentes, título e resumo preenchidos, data válida, tema e tempo de leitura. Conferir fontes e ligações. Mostrar a página no browser em desktop e telemóvel. O leitor já apresenta o título do índice como `h1`; começar o Markdown pelo corpo e usar `h2` nas secções, para não duplicar o título.

A revisão só conta quando o resultado contém edição ou comentários sobre o texto e o copy fornecidos. Um estado técnico de sucesso acompanhado apenas de chamadas de ferramentas, comandos ou pedidos de leitura não é uma revisão: conservar essa saída e repetir com um contexto exclusivamente editorial, sem ferramentas.

As referências numeradas podem manter uma numeração global por investigação. Cada artigo inclui apenas as fontes que cita. O texto distingue o anúncio do fabricante dos testes que a Skeuo efetivamente realizou.

## Publicar e confirmar

1. Atualizar `main` com fast-forward e conferir o estado de trabalho. Não sobrescrever alterações alheias, fazer force-push ou resolver conflitos automaticamente.
2. Rever `git diff`, incluindo ficheiros novos e copy do índice. Não acrescentar credenciais, estado privado, respostas integrais das fontes ou ficheiros temporários ao commit.
3. Criar o commit editorial e fazer push normal para `main`.
4. Ler o commit remoto e esperar pelo deploy. Verificar `reports.json` público e o conteúdo exato de cada Markdown publicado, além da leitura no browser.
5. Se o push funcionar mas o deploy não aparecer, comunicar «commit publicado; deploy não confirmado», com o identificador. Nunca declarar a publicação concluída apenas porque o push terminou.

## Rotina diária

Execução diária às 09:00 em `Europe/Lisbon`. A ausência de novidades relevantes dá origem a uma decisão privada de não publicação, não a um artigo de enchimento. Fontes bloqueadas e cobertura incompleta são registadas; não invalidam as restantes histórias com evidência suficiente.

Não prometer uma série histórica de preços enquanto só existir uma consulta. Para hardware, registar loja, país, moeda, referência do produto, IVA, stock e momento da consulta. Produtos esgotados não são ofertas compráveis. Para mercados, distinguir resultados das empresas de variações das ações e não fazer recomendações de investimento.

## Testes operacionais

```sh
python -m unittest discover -s tools -p 'test_*.py' -v
```

O teste de estreia deve incluir duas recolhas sucessivas, revisão Claude real, validação do índice, verificação dos URLs, browser desktop/mobile, push e confirmação do conteúdo servido pela Vercel. O agendamento é confirmado separadamente: a criação do job não prova que uma execução futura tenha terminado com sucesso.
