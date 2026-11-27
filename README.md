# Skeuo

Uma revista independente sobre tecnologias emergentes, observadas através das ideias e ferramentas que lhes deram forma. Lema: “Old forms. New futures.”

## Desenvolvimento

Abre `index.html` num browser. A revista é estática e não requer build, dependências ou backend.

## Publicação

Ligada à Vercel como site estático, com deploy automático a cada push para `main`.

## Relatórios

Os relatórios ficam em `reports/` em Markdown. Atualiza também `reports.json` para os incluir no índice.

## Rotina editorial

Cada novo relatório segue estes passos, por esta ordem. O autor escreve e responde pelo texto; a revisão por modelo é uma etapa de edição, não de autoria.

1. **Escrever o rascunho** em `reports/<slug>.md` e preparar o copy associado: título e resumo (`title` e `dek`) em `reports.json` e, se mudarem, os textos de apresentação da página em `index.html`.
2. **Rever com o Claude Code CLI antes de publicar.** O rascunho e o copy associado têm de ser revistos com `--model claude-opus-5-5`. A revisão melhora clareza, ritmo e voz, mas preserva todas as alegações e todos os links: não acrescenta factos nem fontes e assinala dúvidas em vez de as resolver.
3. **Confirmar os factos nas fontes primárias.** O autor verifica cada alteração com impacto factual e corrige ou rejeita as que não tenham evidência.
4. **Rever o resultado final**, com `git diff` e com a página aberta no browser.
5. **Só depois publicar**, com push para `main`.

Exemplo de revisão (o texto entra por stdin e `--tools ""` desativa as ferramentas, pelo que o modelo não lê nem altera ficheiros; o resultado aparece no terminal para o autor rever):

```sh
cat reports/<slug>.md reports.json | claude -p --model claude-opus-5-5 --tools "" \
  "Revê este rascunho e o respetivo título e resumo em português europeu, com a voz da Skeuo: concisa, curiosa e acessível, a tratar o leitor por tu. Preserva todas as alegações, nomes de produtos e links. Não acrescentes factos nem fontes. Assinala dúvidas factuais em vez de as corrigir."
```

Voz: português europeu, frases curtas e concretas, sem chavões de marketing nem exageros. A marca é Skeuo e o lema é sempre “Old forms. New futures.”
