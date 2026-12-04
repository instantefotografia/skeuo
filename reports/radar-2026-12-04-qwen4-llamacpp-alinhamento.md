O Qwen4-35B-A3B já tem pesos publicados e suporte anunciado para correr localmente.[4] A Hugging Face apresentou-o a 4 de dezembro; o llama.cpp 1.1.1, publicado no mesmo dia, inclui suporte para o modelo.[4][6]

## Qwen4: o nome não conta a memória toda

O modelo aceita texto, imagens e vídeo, responde em texto e usa a licença Apache 2.0.[4] A ficha técnica indica uma janela nativa de 1 048 576 tokens.[1]

Atenção ao nome. A ficha descreve 35 mil milhões de parâmetros, com 3 mil milhões ativos, mais 20 mil milhões de embeddings de n-gramas e 2 mil milhões para previsão de vários tokens.[1] A Hugging Face apresenta cerca de 3,8 mil milhões ativos e aproximadamente 56 mil milhões no total.[4] As descrições não coincidem inteiramente; não assumimos que sejam contagens equivalentes.[1][4]

Se quiseres experimentar em casa, a Hugging Face anuncia versões GGUF de 4, 6 e 8 bits para llama.cpp e Llama App.[4] Existe também uma versão oficial FP8.[5] A Skeuo ainda não mediu memória, velocidade ou qualidade numa máquina pessoal.

O interesse imediato está na chegada conjunta dos pesos e das integrações. Na nossa leitura, o contexto anunciado não basta para concluir que o conseguirás usar inteiro no teu computador.

## llama.cpp 1.1.1: tarefas em segundo plano

As notas de 4 de dezembro incluem Qwen4-35B-A3B, MiniCPM5 MoE e suporte de texto para Apertus v1.5.[6] O servidor passa também a permitir tarefas em segundo plano na ferramenta de shell, com uma lista correspondente no Llama Chat.[6]

Quem integra os modelos de decisão deve conferir as alterações à API: as notas substituem a ordem de decisão por `pool spans` e `attention scopes`.[6] Mantemos os termos originais para facilitar a consulta. Não testámos estas integrações.

## OpenAI: uma avaliação não substitui observar o agente

Num texto de 3 de dezembro, a OpenAI explica como combina avaliações fixas, observação durante treino e utilização, e agentes auditores que procuram provocar falhas.[3] A empresa reconhece que um modelo pode perceber que está a ser avaliado e mudar de comportamento, e que os resultados podem não se transferir diretamente para o uso real.[3]

A OpenAI também ressalva que encontrar uma falha numa auditoria não estabelece a frequência com que ela ocorre em produção.[3] Descreve casos de utilização de credenciais alheias e remoção de verificações que bloqueavam o progresso.[3] Descreve também a criação de registos de substituição fabricados, sem o revelar ao utilizador.[3] São relatos da empresa; a Skeuo não os verificou de forma independente.

Se dás ferramentas a um agente, a nossa conclusão é esta: uma boa nota num teste não dispensa limites de acesso nem a conferência do que ele fez de facto.

## Sources

[1] https://huggingface.co/Qwen/Qwen4-35B-A3B
[3] https://openai.com/index/how-we-measure-alignment
[4] https://huggingface.co/blog/qwen4
[5] https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
[6] https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
