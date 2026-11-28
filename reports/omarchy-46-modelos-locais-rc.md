# Omarchy 4.6.0-rc1 leva modelos locais ao painel de agentes

O projeto Omarchy publicou o candidato a lançamento 4.6.0-rc1 em 27 de novembro de 2026. As notas anunciam a instalação de modelos locais a partir do painel de agentes e a possibilidade de usar uma máquina da tua rede Tailscale. É uma versão de teste, não o lançamento estável.[9]

## O que o projeto anuncia

O painel passa a reunir subscrições, fornecedores pagos por utilização e modelos locais. Segundo as notas, o sistema escolhe um modelo do catálogo adequado à máquina e instala-o num contentor restrito sem rede. Os modelos abrem no agente de programação Pi, agora incluído na distribuição, e podem ser partilhados através do Tailscale.[9]

O contentor sem rede e a partilha pelo Tailscale são coisas diferentes; as notas descrevem as duas, mas não fizemos uma auditoria ao isolamento nem testes da configuração resultante.

## Há mudanças fora da IA

O Folio substitui o Nautilus também nas instalações existentes. A mudança de Chromium para Google Chrome como browser predefinido aplica-se às novas instalações; quem atualiza mantém o browser, com uma proposta de mudança para os utilizadores de Chromium.[9]

Esta diferença importa antes de atualizares: algumas escolhas chegam a máquinas existentes e outras apenas às novas instalações.

## Experimentar sem arriscar a máquina principal

O próprio projeto avisa que este candidato pode ter erros e recomenda uma máquina de teste ou, em alternativa, uma cópia de segurança ou snapshot cuja recuperação saibas executar. A Skeuo não instalou esta versão e não confirma as alegações de desempenho das notas.[9]

Entendemos que o Omarchy está a integrar a gestão dos agentes no próprio desktop. Ainda falta testar se a escolha automática de modelos e a partilha remota funcionam bem em hardware pessoal concreto. As notas não substituem esse teste.

## Sources

[9] https://api.github.com/repos/omacom/omarchy/releases/tags/v4.6.0-rc1
