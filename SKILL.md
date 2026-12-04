---
name: analise-dados-insights
description: Analisa uma base de dados tabular (xlsx, csv, tsv) e produz um documento analítico (.docx) com os principais insights, prontos para leitura por um decisor. Use esta skill sempre que o usuário enviar uma planilha/base e pedir para "trazer os principais insights", "analisar essa base", "gerar um relatório/documento analítico", "resumo executivo dos dados", "o que os dados mostram" ou equivalente — mesmo que ele só peça a leitura em texto no chat primeiro, é sinal de que uma versão documentada em .docx pode ser o próximo passo natural, então ofereça. Dispare também quando o usuário pedir para aprofundar, formalizar ou "colocar em documento" uma análise de dados já feita nesta conversa. Não é para dashboards, apps ou visualizações interativas — é para o documento de texto com os achados e as implicações para o negócio.
---

# Análise de dados → documento de insights

Esta skill descreve como transformar uma base tabular crua em um documento
analítico que um decisor de negócio (marketing, produto, operações) consegue
ler e agir a partir dele. O valor não está em descrever a planilha — está em
encontrar os 4-6 achados que realmente mudam uma decisão, sustentados por
números exatos.

Esta skill produz o **documento de leitura** (.docx). Quando o pedido for
"monte uma apresentação/deck executivo" a partir da mesma análise, use a
skill `apresentacao-executiva-dados` — as duas foram desenhadas para
compartilhar o mesmo raciocínio analítico e podem ser usadas em sequência
(primeiro o documento, depois o deck, ou vice-versa) sem refazer a análise.

## Fluxo de trabalho

1. **Leia a base primeiro.** Use a skill `xlsx` (ou leitura de csv/tsv
   direta) para entender colunas, tipos e tamanho antes de rodar qualquer
   script — não assuma nomes de coluna ou grão da tabela.

2. **Identifique a métrica de resultado e as colunas relevantes**, com o
   usuário se não estiver óbvio: qual coluna é o "resultado" que importa
   (cliques, receita, conversões, tickets)? Existe uma coluna categórica
   para segmentar (segmento, canal, região)? Existe uma coluna numérica que
   é insumo controlável (tamanho de conteúdo, preço, tempo de resposta)?
   Existe uma coluna de "investimento/força" que pode estar mal
   direcionada (links internos, orçamento, esforço)? Nem toda base tem
   todas as quatro — use o que existir.

3. **Rode o checklist analítico** com `scripts/exploratory_analysis.py`:

   ```bash
   python scripts/exploratory_analysis.py caminho/base.xlsx \
     --metric "Coluna de resultado" \
     --category "Coluna categórica" \
     --bucket-col "Coluna numérica de insumo" \
     --driver-col "Coluna de investimento/força" \
     --out resumo.json
   ```

   Todos os `--flags` além do arquivo são opcionais — rode sem eles
   primeiro se ainda estiver explorando a base, adicione conforme for
   identificando as colunas certas. Leia
   `references/framework-analitico.md` antes de interpretar a saída — ele
   explica o raciocínio por trás de cada bloco (o que procurar, não só o
   que o número significa isoladamente). Ele também cobre um passo que o
   script não faz sozinho: notar quando colunas ficam faltantes **juntas**,
   o que costuma apontar a origem dos dados faltantes.

4. **Escolha os achados, não use todos os blocos.** Da saída do script,
   selecione o que é genuinamente surpreendente ou acionável — geralmente
   4 a 6 achados. Um achado fraco forçado em uma seção obrigatória enfraquece
   o documento inteiro.

5. **Escreva o documento** seguindo `references/estrutura-documento.md`
   (capa, visão geral, achados principais, recomendações, notas
   metodológicas quando relevante) e a skill `docx` para a mecânica de
   criação do arquivo. Números sempre exatos e no formato brasileiro
   (vírgula decimal) — nunca estimados ou arredondados de cabeça.

6. **Ligue cada recomendação a um achado específico.** Se uma recomendação
   não decorre de nenhum achado levantado, ela não pertence a este
   documento.

## Regras que não têm exceção

- **Nunca invente ou estime um número.** Todo dado no documento precisa vir
  do script ou de um cálculo equivalente rodado sobre a base real.
- **Não copie a tabela bruta para o documento.** Tabelas no corpo do texto
  existem só para comparar poucos valores lado a lado (ex.: métricas por
  segmento) — nunca como anexo da planilha inteira.
- **O título de cada achado é a conclusão**, não o nome da métrica (ver
  exemplos em `references/estrutura-documento.md`).

## Arquivos desta skill

- `scripts/exploratory_analysis.py` — roda os 7 blocos do checklist
  analítico sobre a base e imprime + salva um JSON com os números.
- `references/framework-analitico.md` — o raciocínio por trás de cada
  bloco: o que procurar e como virar achado.
- `references/estrutura-documento.md` — o template de seções do .docx e as
  convenções de escrita/formatação.
