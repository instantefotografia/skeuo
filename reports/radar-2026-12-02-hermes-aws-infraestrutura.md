O Hermes Agent tem uma nova versão estável; a AWS recebe mais modelos e infraestrutura para agentes.[1][2][3] Este radar reúne anúncios de 1 e 2 de dezembro e recupera uma proposta da OpenAI de 30 de novembro. Separa o que os fornecedores dizem estar disponível do que ainda estão a preparar.

## Hermes 0.23.6: atenção aos plugins e à memória

As notas do Hermes Agent 0.23.6 indicam 1 de dezembro como data de lançamento, mas a API do GitHub regista a publicação às 05:35 UTC de 2 de dezembro.[1] É uma versão de manutenção; as notas completas do ciclo ficam para a 0.24.0.[1]

Duas mudanças merecem atenção antes de atualizares. Feishu/Lark, QQ Bot, DingTalk e Weixin passam do núcleo para plugins; segundo as notas, as instalações que já os usam recebem o plugin automaticamente.[1] Os fornecedores de memória ByteRover e RetainDB são removidos.[1]

Como atualizas depende de como instalaste: as notas indicam a Microsoft Store para a aplicação da loja, `hermes update` para a CLI e as imagens `stable` ou `latest` para Docker/Hermes Cloud.[1] O desktop instalado por `.exe` ou `.dmg` não muda nesta versão e espera pelo próximo pacote.[1] São instruções do projeto, não uma atualização testada pela Skeuo.

## OpenAI na AWS: disponível, em pré-visualização e a caminho

A OpenAI anunciou em 1 de dezembro uma expansão da parceria com a AWS.[2] O Amazon Bedrock Managed Agents for OpenAI está em pré-visualização pública, para agentes que mantêm contexto ao longo de tarefas mais demoradas.[2]

Para encontrar falhas exploráveis e testar defesas, clientes AWS elegíveis podem aceder ao GPT-6 Cyber através de Daybreak Red e ao GPT-6 Sol e GPT-6 Luna através de Daybreak Blue.[2] O GPT-6.2 Cyber foi anunciado para breve no Bedrock; não deve ser confundido com os modelos já acessíveis.[2]

A OpenAI anunciou ainda até 25 milhões de dólares em créditos AWS financiados pela OpenAI para clientes elegíveis de setores de serviços essenciais: 50 mil dólares por cliente, para modelos Daybreak abrangidos, com validade até 31 de março de 2027.[2]

## Vera Rubin chega ao EC2; AMD e HPE reforçam a parceria

Também em 1 de dezembro, a NVIDIA anunciou disponibilidade geral dos Amazon EC2 P7-VeraRubin UltraServers e das instâncias P7-Rubin.[3] Levar à AWS infraestrutura baseada no CPU Vera ainda é trabalho em curso, segundo a NVIDIA.[3]

A AMD e a HPE anunciaram a expansão da sua colaboração em 2 de dezembro.[4] O comunicado apresenta a HPE como um dos primeiros fabricantes a fornecer o rack de IA Helios e acrescenta quatro servidores ProLiant Gen13 com EPYC de sexta geração.[4] O novo rack Helion para agentes é descrito como uma colaboração em desenvolvimento.[4]

A Skeuo não testou estes sistemas nem comparou preços ou desempenho; os comunicados não permitem concluir que ficou mais barato correr o teu agente.

## Uma proposta da OpenAI, não um acordo entre laboratórios

No comunicado de 30 de novembro, a OpenAI propõe limites evolutivos à capacidade da superinteligência e a exigência de salvaguardas antes de ultrapassar sucessivos patamares.[5] Defende padrões partilhados e o uso de perplexidade juntamente com outras avaliações para definir esses patamares.[5] É a posição da empresa, não um padrão acordado entre laboratórios.[5]

## Sources

[1] https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6
[2] https://openai.com/index/openai-aws-reinvent-2026
[3] https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai
[4] https://ir.amd.com/news-events/press-releases/detail/1308/amd-and-hpe-accelerate-ai-deployment-and-enterprise-modernization-for-customers
[5] https://openai.com/index/people-must-remain-in-control-of-the-future
