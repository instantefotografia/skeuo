## Hermes 1.0: o agente remoto pode usar o teu computador

O Hermes Agent 1.0.0, publicado a 8 de dezembro, redesenha o Desktop e a interface web.[22] A versão junta também as alterações das 0.23.1 a 0.23.6, por isso nem tudo o que se segue é novo.[22]

A novidade mais prática é o acesso remoto ao computador: um agente alojado na cloud ou num servidor pode executar comandos, ler e editar ficheiros e usar o ecrã do computador onde tens o Desktop aberto.[22] O acesso vem desligado e podes exigir autorização sempre que for usado.[22] As aprovações para comandos perigosos continuam em vigor.[22]

As notas de lançamento descrevem ainda uma gestão centralizada dos servidores MCP e a possibilidade de retomar subagentes interrompidos.[22] Há também novos limites: por defeito, os turnos iniciados de forma autónoma passam a recusar merges, lançamentos e pushes para `main`.[22]

Fica uma ressalva: o projeto avançou apesar de falhas em alguns testes de CI e de atualização no Windows x64, que atribui à infraestrutura de testes.[22] Não testámos esta versão.[22]

## Earshot: o Transcribe 2 Nano passa a correr no browser

Depois do lançamento do Cohere Transcribe 2, Robert Wittams apresentou o Earshot a 8 de dezembro.[25][26] A aplicação usa uma conversão do Nano para ONNX, quantizada a 4 bits, que corre com WebGPU ou, em alternativa, com WebAssembly.[25][26] A ficha indica cerca de 286 MB de download na versão WebGPU e esclarece que se trata de uma conversão dos pesos, não de um novo treino.[25][26]

Segundo o autor, o Earshot transcreve áudio do microfone, de ficheiros multimédia ou de outra janela e distingue quem está a falar, sem que o áudio saia do dispositivo.[25] Em vez de instalares e servires o modelo, podes experimentar a transcrição diretamente no browser.[25]

O autor relata ganhos de velocidade com WebGPU, mas não avaliámos o desempenho, a privacidade nem a qualidade em português europeu.[25][26] Os números da ficha são medições do projeto, não da Skeuo.[25][26]

## Claude restringe a investigação para quebrar criptografia

A 8 de dezembro, a Anthropic anunciou uma alteração à política de utilização e novas salvaguardas no Opus 5.5, Fable 5.2 e Mythos 5.2.[24] A política proíbe desenvolver métodos novos ou melhorados para quebrar criptografia amplamente utilizada ou resolver os problemas matemáticos em que assenta a sua segurança.[24]

A empresa separa esse trabalho da correção de erros em código criptográfico ou da adição de encriptação a uma aplicação, que quer continuar a permitir.[24] Admite, porém, que as salvaguardas podem bloquear investigação matemática legítima e gerar falsos positivos.[24] A restrição aplica-se também aos clientes do Cyber Verification Program.[24]

## OpenTTD 16 ainda em testes

O OpenTTD 16.0-RC3 saiu a 8 de dezembro.[27] No Windows, corrige o controlador D3D11 e a saída do modo de ecrã inteiro.[27] Corrige também o tratamento de nomes de ficheiros e atualiza as fontes TTF para a versão 0.9.2.[27] Continua a ser um candidato a lançamento: a página oficial indica a 15.3 como versão estável.[27] Não testámos o jogo.[27]

## Sources

[22] https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.0 — hermes-release

[24] https://claude.com/changelog/cyber-safeguards-cryptanalysis — anthropic-crypto

[25] https://robert.wittams.com/posts/earshot — earshot

[26] https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4/raw/main/README.md — earshot-card

[27] https://www.openttd.org/news/2026/12/08/openttd-16-0-rc3.html — openttd-rc3
