A Cohere lançou a 7 de dezembro o Transcribe 2 e o Transcribe 2 Nano, dois modelos de reconhecimento de fala com pesos no Hugging Face e licença Apache 2.0.[22] O primeiro tem 2 mil milhões de parâmetros; o Nano, 450 milhões.[23][24]

Se queres transcrever entrevistas ou ditar texto sem depender de um serviço remoto, podes correr ambos no teu dispositivo ou numa infraestrutura à tua escolha.[22] Isso não quer dizer que qualquer portátil os execute com a mesma rapidez. Não instalámos os modelos nem medimos memória ou latência.

## Português e escolha do tipo de transcrição

Os dois modelos cobrem 14 línguas, incluindo português, e acrescentam deteção automática da língua e marcas temporais por palavra, sem distinguir português europeu de português do Brasil na lista de línguas.[23][24] O comportamento com sotaques portugueses, fala sobreposta ou nomes próprios fica por testar.

Podes escolher entre uma transcrição literal, que conserva hesitações e repetições, e o modo `clean`, que as remove.[23][24] Num ditado, limpar essas marcas pode ajudar; numa entrevista em que a forma de falar também conta, convém preservá-las.

## Instalação com uma versão ainda por publicar

As fichas indicam suporte em Transformers, com Python 3.11 ou superior, mas avisam que o código está no ramo principal da biblioteca e só entrará na próxima versão publicada.[23][24] Para seguir essas instruções hoje, tens de instalar a versão de desenvolvimento, e não apenas atualizar um pacote estável.

A licença e os pesos permitem experimentar os modelos fora de uma API comercial.[22] Para escolher entre o Nano e o modelo maior, começaria pela mesma amostra de áudio em ambos: erros nos nomes, hesitações omitidas e tempo de espera são mais úteis do que uma promessa genérica de precisão.

## Sources

[22] https://cohere.com/blog/transcribe-2 — cohere
[23] https://huggingface.co/CohereLabs/cohere-transcribe-2.0/raw/main/README.md — cohere-full
[24] https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/raw/main/README.md — cohere-nano
