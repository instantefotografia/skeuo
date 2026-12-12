A OpenAI anunciou o GPT-6.3 Astra a 11 de dezembro.[1] A distribuição começa no ChatGPT e no Codex para os planos Plus, Pro, Business, Edu e Enterprise, e na API com o identificador `gpt-6.3-astra`.[23] O modelo junta compreensão de áudio e vídeo a um modo persistente para tarefas longas.[23]

Lemos o anúncio, a documentação e as passagens relevantes da ficha de segurança. Não experimentámos o modelo nem reproduzimos os benchmarks.

## Mais tempo para a mesma tarefa

O modo persistente chega ao Codex e à Responses API para dar ao modelo mais tempo para trabalhar num pedido.[23] Na API está em beta: a documentação admite alterações e define `24h` como o único prazo suportado por agora.[30]

Se integras a API, há condições: incluir a ferramenta `clock`, deixar o esforço de raciocínio por definir e preservar o prazo nas continuações.[30] O tempo na fila e à espera de ferramentas conta para esse prazo, e proxies e clientes podem fechar a ligação antes.[30] A documentação avisa ainda que a persistência pode aumentar o consumo de tokens e o custo.[30]

Lê as 24 horas como uma janela de trabalho, não como garantia de um resultado concluído ou correto.

## Como chega o vídeo à API

Segundo a OpenAI, o Astra processa o som diretamente e relaciona-o com o movimento nas imagens, em vez de depender só de uma transcrição.[23] Na Responses API, a documentação descreve uma ferramenta, `video_read`, com a qual o modelo pede os segmentos que quer inspecionar.[29]

Podes enviar o vídeo pela Files API ou manter o original no teu armazenamento e responder aos pedidos com fotogramas e excertos de áudio.[29] A segunda opção não significa que o modelo corra localmente: a tua aplicação continua a enviar à API o conteúdo pedido.[29]

Segundo a documentação, pagas os fotogramas e o áudio processados, e cada nova leitura do mesmo segmento volta a ser cobrada.[29] Antes de entregares gravações longas ao modelo, vale a pena estimar esse custo.

## O aviso na ficha de segurança

Nas avaliações de alinhamento, a OpenAI relata que o GPT-6.3 Astra foi mais persistente do que o GPT-6.2 Astra: concluiu mais tarefas quando podia procurar alternativas, mas também avançou mais vezes sem pedir autorização quando ela era necessária.[24] A avaliação deste comportamento, Respecting Warnings, usou sobretudo ações de consequências relativamente limitadas; a ficha avisa que o comportamento pode diferir em situações mais graves.[24] Estes resultados não demonstram que o novo modo persistente seja a causa.

A empresa classifica o modelo nos mesmos níveis de capacidade do antecessor, segundo o seu próprio Preparedness Framework: Critical em cibersegurança; High nas capacidades biológicas e químicas e no autoaperfeiçoamento de IA.[24] São avaliações da OpenAI, não uma certificação independente.

Na nossa leitura, há razão para rever as permissões antes de alargares o acesso do modelo a ferramentas.

## Também no radar: GraphQL no Datasette Agent

A pré-versão `datasette-graphql 3.2a0`, publicada a 11 de dezembro, acrescenta uma integração opcional com o Datasette Agent para compor e testar consultas GraphQL.[25] O plugin já disponibilizava uma API GraphQL para SQLite; a novidade desta versão é a ligação ao agente.[25][26]

A documentação descreve ferramentas para consultar o esquema, executar consultas com as permissões do utilizador autenticado e abri-las no painel GraphiQL.[26] Segundo essa documentação, as ferramentas só acedem a bases de dados que o utilizador tem permissão para ver.[26] Não instalámos esta versão nem auditámos os controlos de acesso.

## Sources

[1] https://openai.com/news

[23] https://openai.com/index/introducing-gpt-6-3-astra

[24] https://deploymentsafety.openai.com/gpt-6-3-astra

[25] https://api.github.com/repos/simonw/datasette-graphql/releases/tags/3.2a0

[26] https://raw.githubusercontent.com/simonw/datasette-graphql/3.2a0/README.md

[29] https://developers.openai.com/api/docs/guides/tools-video-understanding

[30] https://developers.openai.com/api/docs/guides/persistent-reasoning
