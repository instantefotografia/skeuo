O llama.cpp 1.2.0 e o Hermes 1.0.6 foram publicados a 16 de dezembro, com novidades no chat local e uma correção das notificações móveis, respetivamente.[29][24]

## llama.cpp 1.2.0: transcrição e mais controlo no chat

As notas da versão 1.2.0 incluem suporte para o Cohere Transcribe 2.0, um modelo de reconhecimento de fala, e um modo de serviço no `llama-server`, com um socket de controlo e comandos `llama service`.[29]

No Llama Chat, o MCP passa a ser uma extensão integrada, mas vem desligado por defeito.[29] A interface também ganha modos de permissão para ferramentas e compactação automática do contexto.[29]

Para quem já usa modelos locais, há ainda mudanças na cache dos modelos MoE, incluindo reutilização da memória temporária do processamento inicial durante a geração.[29] A Skeuo não mediu ganhos de velocidade ou memória, nem testou a transcrição nesta versão.

## Hermes 1.0.6: emparelhar não bastava

O Hermes 1.0.6 saiu às 23:03 UTC.[24] Segundo as notas, o emparelhamento do telemóvel podia terminar com sucesso enquanto as notificações push continuavam desligadas no Team Gateway.[24] Reiniciar o gateway não resolvia o problema.[24]

A correção mantém as notificações de saída disponíveis em modo relay.[24] Se a configuração móvel do Hermes Cloud ficou a meio, o projeto recomenda repeti-la depois de o gateway atualizar para a versão 1.0.6.[24]

Há uma ressalva para Windows: a versão saiu apesar de ter falhado um teste de instalação e atualização com `install.ps1` e `hermes update`, cuja falha foi aceite na publicação.[24] Isto não prova que a atualização vá falhar na tua máquina, mas o lançamento não passou todos os testes. A Skeuo não instalou os pacotes.

## MHS: agentes a pedir ações a máquinas

A Anthropic, a Arm e o HHMI Janelia estão a alargar o Model Hardware Standard (MHS), desenvolvido para ligar agentes a equipamento físico.[23][30] Continua em fase experimental de investigação; a abertura do código ainda está a ser preparada.[23]

A divisão de responsabilidades merece atenção: o dono do equipamento decide que agentes podem ligar-se e que ações podem pedir; cada dispositivo mantém os seus próprios limites de segurança.[30] É o desenho descrito pelos parceiros, não uma certificação independente de segurança.

As integrações estão em fases diferentes. A Universal Robots já demonstrou agentes a escrever programas para os seus braços robóticos e está a trabalhar para disponibilizar a opção no PolyScope X.[30] A AWS está a acrescentar suporte ao MHS no Strands Agents; a NXP e a Oracle estão a explorar integrações.[23][30] O anúncio não equivale a disponibilidade geral em todos estes produtos.

## Datasette: o agente prepara, tu revês

O plugin `datasette-enrichments` 0.7a0 é uma versão alfa.[26] Com o Datasette Agent também instalado, o agente pode descobrir transformações disponíveis, inspecionar opções, experimentá-las em linhas de amostra e abrir um formulário preenchido para reveres.[26]

A versão também inclui uma transformação para relacionar valores entre tabelas e preencher uma coluna de chave estrangeira.[26] A pré-visualização distingue correspondências, valores em falta e casos ambíguos.[26] As notas indicam ainda controlos para pausar, retomar e cancelar tarefas.[26]

**Limites desta edição:** leitura dos anúncios e das notas de versão, sem testes práticos de software, robótica ou segurança pela Skeuo.

## Sources

[23] https://www.anthropic.com/news/model-hardware-standard-arm

[24] https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.6

[26] https://api.github.com/repos/datasette/datasette-enrichments/releases/tags/0.7a0

[29] https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/v1.2.0

[30] https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard
