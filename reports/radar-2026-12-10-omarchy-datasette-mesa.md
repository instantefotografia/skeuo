O Omarchy publicou uma versão de manutenção pouco depois da meia-noite de 10 de dezembro.[1] Na véspera, saiu um plugin para gerir modelos locais no Datasette.[2] As novas notas do Mesa reúnem correções para jogos.[6]

## Omarchy 4.6.1 corrige falhas gráficas e de atualização

O Omarchy 4.6.1 saiu a 10 de dezembro às 00:47 UTC, sem a classificação de pré-lançamento.[1] As notas indicam o kernel `linux-omarchy` 7.3.6-17 para x86_64 e imagens de instalação reproduzíveis, com ficheiros `.buildinfo` publicados.[1]

A equipa anuncia correções para vídeo de 10 bits que aparecia a preto no Chromium com NVIDIA em Wayland, falhas do Chromium em GPUs AMD GFX6–8 e bloqueios no Apple Silicon M2 Pro ao retomar depois de fechar a tampa.[1] Corrigiu ainda atualizações que falhavam quando restavam módulos NVIDIA DKMS no disco.[1]

Para quem já usa a distribuição, o caminho indicado é `Update > Omarchy`.[1] Não instalámos esta versão nem verificámos as correções nas máquinas afetadas.

## Um plugin leva modelos locais ao Datasette

O `datasette-llama-server` estreou-se em versão alfa a 9 de dezembro.[2] Acrescenta ao Datasette uma página para descarregar modelos GGUF do Hugging Face, carregá-los e escolher quais ficam disponíveis para o Datasette Agent.[3] Executa o `llama-server`, do llama.cpp, num processo separado.[2][3]

A documentação indica suporte para macOS e Linux, mas não para Windows.[3] O plugin principal não inclui o executável `llama-server`: tens de o instalar à parte ou, num Mac com Apple Silicon, usar o pacote complementar `datasette-llama-server-mac`, cuja primeira versão também saiu a 9 de dezembro.[3][4]

Gerir o servidor exige uma permissão específica, negada por defeito.[3] Há ainda um pormenor a ter em conta: apagar um modelo nesta interface remove os ficheiros da cache partilhada do Hugging Face.[3] As outras ferramentas que a usam deixam de ter acesso a esses ficheiros.[3]

Simon Willison apresentou a integração com modelos Qwen numa demonstração do projeto e diz que o conjunto pode funcionar sem ligação à Internet depois de os modelos estarem instalados.[5] Não reproduzimos essa demonstração nem auditámos o tráfego de rede. O interesse está em juntar a gestão dos modelos e a exploração de dados na mesma interface; ainda não testámos a qualidade das respostas.

## Mesa 26.3.2 reúne correções para jogos

As notas de 9 de dezembro apresentam o Mesa 26.3.2 como uma versão de correção de erros, sem novas funcionalidades.[6] A lista inclui falhas no arranque de Alien: Isolation, um encerramento inesperado de Payday 2 na Intel B580 e uma regressão com superfícies de água ausentes ou parcialmente a preto em Far Cry 6 com RADV/RDNA4.[6]

São correções descritas pelo projeto, não resultados de testes nossos. A publicação das notas também não confirma que a tua distribuição já tenha disponibilizado os pacotes.

## Sources

[1] https://api.github.com/repos/omacom/omarchy/releases/tags/v4.6.1 — omarchy

[2] https://api.github.com/repos/datasette/datasette-llama-server/releases/tags/0.1a0 — datasette-release

[3] https://raw.githubusercontent.com/datasette/datasette-llama-server/0.1a0/README.md — datasette-readme

[4] https://api.github.com/repos/datasette/datasette-llama-server-mac/releases/tags/1.1.1a0 — datasette-mac

[5] https://simonwillison.net/2026/Dec/9/running-local-llms — datasette-author

[6] https://docs.mesa3d.org/relnotes/26.3.2.html — mesa
