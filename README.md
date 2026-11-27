# Skeuo

Uma revista independente sobre tecnologias emergentes, observadas através das ideias e ferramentas que lhes deram forma. Lema: “Old forms. New futures.”

## Desenvolvimento

Abre `index.html` num browser. A revista é estática e não requer build, dependências ou backend.

## Publicação

Ligada à Vercel como site estático, com deploy automático a cada push para `main`.

## Relatórios

Os relatórios publicados ficam em `reports/` em Markdown. Atualiza também `reports.json` para os incluir no índice. O repositório GitHub é o arquivo editorial principal; a Vercel publica o conteúdo de `main`.

## Plano editorial e operação do Alfred

**Responsável pela manutenção diária:** Alfred, agente Hermes que corre 24/7 numa VPS. Este plano serve de instrução para a futura implementação do fluxo automatizado. A primeira investigação e os artigos de estreia serão preparados antes da passagem da rotina diária ao Alfred.

### Investigação de estreia

Fazer uma pesquisa de referência sobre as seis áreas da Skeuo:

1. IA, modelos e agentes.
2. IA local, quantização e hardware pessoal.
3. Omarchy, Linux e compatibilidade.
4. Empresas, chips, energia, memória e mercados.
5. Hardware e preços em Portugal, com referências europeias quando úteis.
6. Jogos em Linux, incluindo estratégia e clássicos.

Usar como janela inicial as notícias dos 30 dias anteriores à pesquisa, acrescentando até seis meses de contexto quando uma história o exigir. Publicar um panorama e vários artigos focados nas histórias com fontes suficientes e maior relevância. Não forçar um artigo por tema. Ligar as afirmações às fontes e distinguir anúncios oficiais, análise independente e relatos da comunidade. Indicar datas e explicar quando os dados forem incompletos ou divergirem.

### Formatos recorrentes

- **Resumo diário:** seleção curta do que mudou, com ligações às fontes. Não publicar texto de enchimento num dia sem novidades relevantes.
- **Artigo de fundo:** investigação mais longa quando o tema, a evidência e o interesse justificarem.

Todos os textos devem ser fáceis de ler no telemóvel e partilhar. Cada artigo publicado tem título, resumo, data, tema, tempo de leitura e ligações para as fontes.

### Rotina diária prevista para o Alfred

1. Recolher novidades nas fontes catalogadas, privilegiando páginas oficiais, RSS, anúncios, documentação, repositórios e publicações de investigação. Usar fontes secundárias para contexto e a comunidade como sinal, identificando cada tipo de fonte.
2. Registar a data do acontecimento e da publicação, eliminar duplicados e selecionar o que interessa aos temas da Skeuo.
3. Investigar as histórias selecionadas e associar cada afirmação factual à respetiva fonte.
4. Preparar o resumo diário e, quando houver material suficiente, rascunhos de artigos de fundo.
5. Rever o copy com Claude Code CLI e `claude-opus-5-5`, aplicando também os princípios do [Humanizer](https://github.com/blader/humanizer): cortar fórmulas e repetições sem alterar factos, nomes ou ligações.
6. Atualizar os ficheiros Markdown e `reports.json`, verificar o resultado e publicar através de `main`, que aciona o deploy da Vercel.

Se uma alegação não puder ser confirmada, se as fontes se contradisserem ou se uma fonte estiver indisponível, o Alfred deve deixar a peça em rascunho e explicar a dúvida. Não deve apresentar uma inferência como facto. Para preços, indicar moeda, região, loja e momento da consulta. Para ações e mercados, informar sem dar recomendações de investimento.

### Fontes e preparação técnica

Antes de ativar a rotina, criar um catálogo de fontes com tema, nome, URL, tipo de evidência, método de recolha e frequência. Configurar a execução diária segundo o fuso `Europe/Lisbon`, recolha incremental e deduplicação por URL e conteúdo. Confirmar que o Alfred tem acesso ao GitHub e que a VPS consegue executar o Claude Code CLI com o modelo pedido; não presumir que essas ferramentas ou credenciais já estão configuradas.

O site atual é estático e usa `reports.json` como índice. O plano inicial não exige uma base de dados. Se for útil, criar uma área de rascunhos separada dos artigos publicados. Validar o índice, as ligações e os metadados antes de publicar.

### Entrada em produção

1. Preparar a investigação de estreia e publicar os primeiros artigos.
2. Fazer o Alfred executar a rotina em modo de rascunho durante um período de calibração.
3. Rever as recolhas, fontes, relevância e copy; ajustar os critérios editoriais.
4. Só depois ativar a publicação automática das peças que cumpram os critérios. Dúvidas e falhas ficam em rascunho para revisão.

## Rotina de escrita

Cada novo relatório segue estes passos, por esta ordem. O autor escreve e responde pelo texto; a revisão por modelo é uma etapa de edição, não de autoria.

1. **Escrever o rascunho** em `reports/<slug>.md` e preparar o copy associado: título e resumo (`title` e `dek`) em `reports.json` e, se mudarem, os textos de apresentação da página em `index.html`.
2. **Rever com o Claude Code CLI antes de publicar.** O rascunho e o copy associado têm de ser revistos com `--model claude-opus-5-5`. A revisão melhora clareza, ritmo e voz, preservando alegações e ligações; não acrescenta factos nem fontes e assinala dúvidas em vez de as resolver.
3. **Aplicar a revisão de estilo Humanizer.** Cortar fórmulas, clichês e padrões repetitivos, incluindo travessões usados como conector universal. Manter uma construção quando ela expressa o sentido pretendido. O objetivo é clareza e voz própria, não contornar detetores de IA.
4. **Confirmar os factos nas fontes primárias.** O autor verifica cada alteração com impacto factual e corrige ou rejeita as que não tenham evidência.
5. **Rever o resultado final** com `git diff` e com a página aberta no browser.
6. **Só depois publicar**, com push para `main`.

Exemplo de revisão. O texto entra por stdin e `--tools ""` desativa as ferramentas, pelo que o modelo não lê nem altera ficheiros; o resultado aparece no terminal para o autor rever:

```sh
cat reports/<slug>.md reports.json | claude -p --model claude-opus-5-5 --tools "" \
  "Revê este rascunho e o respetivo título e resumo em português europeu, com a voz da Skeuo: concisa, curiosa e acessível, a tratar o leitor por tu. Preserva alegações, nomes de produtos e ligações. Não acrescentes factos nem fontes. Assinala dúvidas factuais em vez de as corrigir. Remove fórmulas feitas e repetições sem uniformizar a voz."
```

Voz: português europeu, frases curtas e concretas, sem chavões de marketing nem exageros. A marca é Skeuo e o lema é sempre “Old forms. New futures.”

## Domínios: referência de preços

Consulta feita em 27 de novembro de 2026, apenas por curiosidade. Valores em USD para registo anual de nomes não premium; preços e disponibilidade podem mudar, e o preço de um nome específico pode ser diferente.

| Extensão e fornecedor | Registo | Renovação |
|---|---:|---:|
| `.com` — Vercel | $6.99 | $12.03 |
| `.com` — Porkbun | $11.81 | $11.81 |
| `.org` — Vercel | $9.99 | $10.99 |
| `.net` — Vercel | $9.99 | $13.50 |
| `.xyz` — Vercel | $1.49 | $13.00 |

Fontes: [preços de domínios da Vercel](https://vercel.com/domains/pricing) e [preços .com da Porkbun](https://porkbun.com/products/domains/com). O endereço gratuito atual é `skeuo-magazine.vercel.app`; não foi comprado nem registado qualquer domínio.
