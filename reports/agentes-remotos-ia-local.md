# O agente pode ficar noutra máquina enquanto levas o portátil

A LM Studio anunciou, em 16 de novembro de 2026, controlo remoto entre computadores para o Bionic. A proposta é deixar um agente numa máquina anfitriã e gerir os projetos e sessões desse agente a partir de outra.[4]

## Onde corre o trabalho

Segundo o anúncio, a máquina anfitriã pode ser um portátil, um PC, uma máquina de desenvolvimento ou uma VM na cloud. Nas máquinas sem ecrã, a instalação usa o daemon llmster. A empresa diz que o agente pode continuar a trabalhar quando fechas o portátil que o controla.[4]

Há aqui duas escolhas: onde está a interface e onde corre o trabalho. Controlo remoto não quer dizer que tudo corra offline, nem que todos os modelos sejam locais.

A LM Studio afirma que a ligação usa encriptação de ponta a ponta através do LM Link. Aqui citamos a descrição do fabricante; não auditámos essa proteção nem instalámos o produto para a testar.[4]

## A memória continua a contar

Num texto técnico publicado no mesmo dia, a Ollama e a Together AI explicam a reutilização de prefixos entre pedidos. Se o início do prompt se mantiver igual, o motor pode aproveitar trabalho anterior. A correspondência termina no primeiro token diferente; o que vier depois tem de ser processado novamente.[5]

O texto também aponta a memória disponível para a cache como limite ao número de pedidos simultâneos na GPU. Não fornece uma configuração universal de RAM ou VRAM para o teu computador, nem nós a inferimos daqui.[5]

Se estás a ponderar uma máquina dedicada, separa a decisão em duas: os recursos necessários ao teu modelo e a forma de lhe acederes. Um anúncio de controlo remoto resolve sobretudo a segunda questão. A primeira continua a exigir medições com o teu modelo, contexto e carga de trabalho.

## Sources

[4] https://lmstudio.ai/blog/agent-remote-control
[5] https://ollama.com/blog/open-models-long-horizon-agents
