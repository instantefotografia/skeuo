O Hermes Agent 1.0.3 saiu a 12 de dezembro, com um aviso para quem atualiza a aplicação Windows.[23] No mesmo dia, um novo plugin do Datasette passou a permitir iniciar sessão com uma identidade Bluesky ou AT Protocol.[24][27]

## Hermes 1.0.3: atenção à atualização no Windows

A versão estável reúne alterações posteriores à 1.0.2 para desktop, Microsoft Store, CLI, Docker e Hermes Cloud.[23] O projeto promete notas completas para a 1.1.0.[23]

O cuidado imediato está nas aplicações Windows do tipo Store ou App Installer entre as versões 1.0.0 e 1.0.2.[23] Segundo as notas, a atualização falha com o erro `0x80073D02` enquanto o gateway está a correr.[23] A solução indicada: mantém aberta a janela de atualização, termina o processo do gateway (`python.exe`) no Gestor de Tarefas e repete a atualização.[23] Depois de instalada a 1.0.3, o atualizador passa a parar o gateway por si.[23]

O projeto aceitou publicar a versão com um teste E2E do desktop Linux falhado.[23] A falha não prova que toda a aplicação esteja avariada, mas o lançamento não passou todos os testes.[23]

## Datasette: entrar com Bluesky sem registar uma aplicação OAuth

O `datasette-auth-atproto` 0.1 acrescenta ao menu do Datasette a opção de iniciar sessão com Bluesky.[27] Segundo Simon Willison, não precisas de registar antes uma integração no painel de um fornecedor OAuth.[24]

O README desta versão indica compatibilidade com o Datasette 0.65.x e com o 1.0a48 ou posterior.[28] Introduzes o identificador da conta ou um DID e autorizas a entrada no servidor da tua conta.[28] A documentação inclui servidores AT Protocol alojados pelo próprio utilizador.[28]

A simplicidade tem condições. Em produção, a instância tem de estar acessível por HTTPS na porta 443; um endereço com porta explícita, como `:8443`, é rejeitado.[28] As regras de permissões devem usar o DID permanente, não o nome da conta, que pode mudar.[28]

O plugin pede apenas o âmbito `atproto` e, segundo a documentação, descarta os tokens de acesso depois de verificar a conta.[28] Trata da autenticação; as permissões sobre os dados continuam a configurar-se no Datasette.[28]

*Não instalámos esta versão do Hermes nem testámos o fluxo de autenticação. Este texto baseia-se nas notas de lançamento, no anúncio do autor e na documentação do plugin.*

## Sources

[23] https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.3

[24] https://simonwillison.net/2026/Dec/12/datasette-auth-atproto

[27] https://api.github.com/repos/datasette/datasette-auth-atproto/releases/tags/0.1

[28] https://raw.githubusercontent.com/datasette/datasette-auth-atproto/0.1/README.md
