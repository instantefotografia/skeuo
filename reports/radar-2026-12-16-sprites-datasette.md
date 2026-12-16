A Fly.io anunciou a disponibilidade geral do Sprites 2.0 a 15 de dezembro.[23] No mesmo dia, saiu um plugin alfa que permite ao Datasette Agent executar Bash e Python num Sprite separado por conversa.[26][27] Para quem trabalha com dados, há uma utilização concreta: limpar uma cópia de tabelas e trazer o resultado de volta para o Datasette, sem limitar a tarefa a consultas SQL.[26]

A Skeuo leu os anúncios e a documentação. Não executou os serviços nem testou o isolamento.

## Sprites 2.0: cópias do ambiente e controlo de rede

Segundo a Fly.io, podes criar vários Sprites independentes a partir de um checkpoint, cada um com o disco e as definições do original.[23] A versão 2.0 também aceita imagens próprias, acesso por SSH e transferência de ficheiros por SCP ou SFTP; cada ambiente corre agora com systemd completo.[23]

O fornecedor diz que as regras de saída podem filtrar por host, caminho e método HTTP e são aplicadas fora da máquina virtual, onde o código do Sprite não as pode alterar.[23] Isto descreve a arquitetura anunciada, não uma auditoria independente.

Há ainda limites de despesa por Sprite, mas não são um corte instantâneo: a Fly.io verifica o consumo a intervalos de alguns minutos e interrompe o ambiente depois de ultrapassado o limite.[23] Conta com essa margem em vez de tratar o valor como um teto exato.

## Datasette Agent: sem internet à partida, mas na cloud

O `datasette-agent-sandbox-sprites` 0.1a0 é uma versão alfa, publicada a 15 de dezembro, e requer Python 3.11 ou posterior.[26][27] Usa a API Sprites 2 e precisa de um token da organização com permissões para criar ambientes, transferir ficheiros e executar comandos.[26]

A documentação indica que cada conversa começa sem acesso à internet. Tu aprovas cada alargamento, para nomes de domínio específicos ou para toda a internet; o plugin confirma as alterações relendo as regras aplicadas na Fly.io.[26] O envio de bases de dados e as ferramentas `ds` que consultam dados em direto repõem o modo sem internet antes de partilhar dados com o Sprite.[26]

Esse modo não torna a execução local. Os dados já estão num ambiente remoto e voltar a permitir internet pode expor o que ficou lá guardado.[26] A recomendação do próprio projeto é separar as conversas de recolha na web das de limpeza de dados privados.[26]

Também há uma tarefa de manutenção: um Sprite pode continuar a existir depois de desligares o servidor Datasette e pode gerar custos enquanto este está parado.[26] Verifica e elimina os ambientes de que já não precisas; fechar a aplicação não equivale a apagá-los.

## Datasette 1.0a49: reorganizar tabelas pela interface

A 16 de dezembro, o Datasette publicou a versão de pré-lançamento 1.0a49.[25] A interface permite extrair colunas para outra tabela e deixar uma chave estrangeira no lugar; há também um explorador de API redesenhado.[25] O registo de permissões passa a distinguir uma consulta para decidir se mostra um botão da verificação usada numa ação efetiva, como apagar uma linha.[25]

Se usas um template próprio `api_explorer.html`, as notas avisam que o novo explorador quebra a compatibilidade com esses templates.[25] Continua a ser alfa: isto ainda não é o Datasette 1.0 final.[25]

## Sources

[23] https://fly.io/changelog/sprites-2-0-is-generally-available

[25] https://api.github.com/repos/simonw/datasette/releases/tags/1.0a49

[26] https://raw.githubusercontent.com/datasette/datasette-agent-sandbox-sprites/0.1a0/README.md

[27] https://api.github.com/repos/datasette/datasette-agent-sandbox-sprites/releases/tags/0.1a0
