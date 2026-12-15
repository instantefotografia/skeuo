A OpenAI anunciou o Skydive a 14 de dezembro: um assistente que vê o ecrã do Mac e opera aplicações por voz ou texto.[23] O acesso em Portugal depende do plano, e a documentação merece uma leitura antes de lhe entregares o rato.[31]

## Skydive: em Portugal, só com Business Premium

O Skydive chega através da aplicação ChatGPT para macOS.[31] No lançamento, o Pro só tem acesso fora do Espaço Económico Europeu, do Reino Unido e da Suíça.[31] O Business Premium tem acesso também nessas regiões.[31] Plus e Business Standard ficam de fora, e o Windows não é suportado.[31]

A ficha de segurança identifica o modelo como GPT-6.1 Terra.[32] O apêndice sobre Skydive foi acrescentado a 14 de dezembro, embora a página mantenha a data original de outubro.[32]

O anúncio diz que podes retomar o controlo movendo o rato, mas a ajuda avisa que algumas ações podem continuar e que o agente pode voltar a controlar o ponteiro quando paras.[23][31] Para terminar a tarefa, usa o botão Stop.[31] A ajuda também prevê dois toques em Esc num segundo, com uma exceção: se o cursor estiver ativo no campo de texto, recomenda Stop, porque Esc pode apagar o rascunho.[31]

Segundo a OpenAI, o vídeo do ecrã e o áudio não são guardados.[23] Isso não significa ausência de registos: se os controlos de segurança detetarem um problema, a empresa pode conservar transcrições, um resumo textual do ecrã e o histórico de ações.[23]

## Hermes 1.0.4: atenção ao reinício no Windows

A versão estável foi publicada no GitHub a 14 de dezembro, às 15:00 UTC, apesar de as notas indicarem dia 13.[26] Se atualizares a aplicação Windows a partir da 1.0.3, tens de a voltar a abrir pelo menu Iniciar: o atualizador instala a 1.0.4, mas não consegue reabri-la.[26] Segundo as notas, não há perda de dados e as atualizações a partir da 1.0.4 já reabrem a aplicação.[26]

A publicação manteve duas exceções nos testes: dois grupos de testes ponta a ponta (E2E) do desktop Linux falharam e foram dispensados para permitir o lançamento.[26] O rótulo de versão estável não elimina essa ressalva.

## sqlite-utils 4.4 corrige uma regressão da 4.3

A versão 4.4, publicada a 14 de dezembro, corrige uma regressão que tornava `table.insert_all()` mais lento na 4.3.[27] Acrescenta ainda `before_swap=` a `table.transform()` e `table.extract()`.[27] Serve para inspecionar ou modificar a tabela de substituição depois de as linhas serem copiadas e antes de ela substituir a original.[27]

A Skeuo verificou anúncios e documentação, mas não testou o Skydive, a atualização do Hermes ou o sqlite-utils. Não medimos velocidade nem reproduzimos os testes de segurança.

## Sources

[23] https://openai.com/index/meet-skydive

[26] https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.4

[27] https://api.github.com/repos/simonw/sqlite-utils/releases/tags/4.4

[31] https://help.openai.com/articles/20001745

[32] https://deploymentsafety.openai.com/gpt-6-1-terra/skydive
