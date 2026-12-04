# Framework analítico — como ler uma base tabular em busca de achados

Este checklist é o que separa "descrever a planilha" de "gerar insight". Ele
não é específico de SEO — vale para qualquer base tabular com uma métrica de
resultado (cliques, receita, conversões, tickets, churn) e algumas colunas
descritivas. `scripts/exploratory_analysis.py` automatiza o cálculo de cada
bloco; este documento explica o raciocínio por trás de cada um, para saber
o que procurar no resultado e como transformar o número em frase.

## Antes de tudo: entenda o grão da tabela

Cada linha é o quê? Uma página, um cliente, um pedido, um dia? Isso muda
totalmente a leitura. Confirme isso lendo os nomes das colunas e 3-5 linhas
de exemplo antes de rodar qualquer estatística — evita interpretar errado
(ex.: tratar uma tabela "por sessão" como se fosse "por usuário único").

## Bloco 1 — Estrutura e completude

Não é só "quantas linhas e colunas". Dados faltantes raramente são
aleatórios — eles têm padrão, e o padrão é informação:

- **Colunas que faltam sempre juntas** apontam para uma fonte de dados
  diferente (ex.: métricas de analytics só existem para linhas com sessão
  registrada; campos de conteúdo só existem para páginas indexadas). Isso
  vira um achado: "só X% das linhas têm dado de engajamento, e é porque..."
  — não um problema a esconder.
- **% de faltantes muito alto (>50%) numa coluna importante** é, em si, um
  achado sobre a cobertura dos dados, não apenas uma limitação metodológica
  a mencionar de passagem.
- Duplicatas exatas indicam problema de extração/join — vale checar antes
  de qualquer estatística, porque inflam somas e médias.

## Bloco 2 — Estatística descritiva

Serve para uma coisa específica: notar quando **média e mediana divergem
muito**. Isso é o sinal mais barato de que a distribuição é assimétrica
(cauda longa) — e cauda longa muda a recomendação inteira. Se a média de
"Clicks" é 6 mas a mediana é 0, a conversa não pode ser "a página média
recebe 6 cliques", tem que ser sobre concentração (bloco 3).

## Bloco 3 — Concentração / Pareto

Sempre que existir uma métrica de resultado, pergunte: **o resultado está
distribuído ou concentrado?** Calcule quanto do total as linhas do topo (1%,
10%, 20%) capturam. Se poucas linhas dominam o total, toda recomendação
subsequente deve refletir isso — não faz sentido propor uma ação uniforme
("otimizar todas as páginas") quando 90% delas dividem 16% do resultado.
Esse é tipicamente o achado mais acionável do documento: ele diz por onde
começar.

## Bloco 4 — Correlação com a métrica

Pergunta: **o que de fato se move junto com o resultado, e o que é ruído?**
Duas leituras úteis:
- Correlações **altas e não óbvias** (ex.: força de link interno, não
  volume de texto) apontam alavancas reais.
- Correlações **baixas em variáveis que a intuição diz que deveriam
  importar** (ex.: tamanho do título, contagem de palavras) são um achado
  por si só — evita que o time invista esforço em algo que os dados não
  sustentam.
Correlação não é causalidade — reporte como "o que se move junto", não como
"o que causa", e sinalize isso no texto quando a diferença importar.

## Bloco 5 — Quebra por categoria

Se existir uma coluna categórica relevante (segmento, canal, região, tipo de
produto), sempre quebre a métrica por ela. O achado interessante quase nunca
é "qual categoria é maior" — é **qual categoria tem o pior desempenho
relativo apesar do maior volume/investimento**. Essa combinação (alto
volume + baixa conversão) é onde uma melhoria pequena gera o maior retorno
absoluto, e por isso normalmente vira a recomendação #1.

## Bloco 6 — Faixas (buckets)

Quando uma variável numérica é um *insumo* controlável (tamanho de texto,
preço, tempo de resposta, número de contatos), não assuma relação linear.
Divida em faixas e compare a métrica média por faixa. Procure
especificamente por um **"ponto ideal" no meio da distribuição** — é um
padrão comum e é uma recomendação muito mais concreta do que "mais é
melhor" ou "menos é melhor" (ex.: conteúdo entre 500-1.000 palavras
performa melhor que conteúdo mais curto E mais longo).

## Bloco 7 — Desalinhamento / desperdício

Procure linhas onde um **recurso investido é alto** (links internos,
orçamento de mídia, horas de suporte) **mas o resultado é zero ou muito
baixo**. Esse cruzamento (`recurso alto` + `resultado nulo`) é o padrão de
"desperdício operacional" — tende a virar uma recomendação concreta e de
ação rápida (redirecionar recurso), diferente das recomendações de médio
prazo que saem dos blocos 3-6. Ajuste o limiar do script (`--driver-col`
usa percentil 90 por padrão) até a lista ficar pequena e nítida o
suficiente para nomear — uma lista de 400 linhas não conta uma história tão
bem quanto uma de 60.

## Do número ao achado

Cada achado do documento final deve ter três partes, nessa ordem:
1. **A frase do achado** — direta, sem jargão, o que os dados mostram.
2. **O número que sustenta** — o dado exato calculado, nunca estimado.
3. **A implicação** — o que muda na decisão de quem lê, em uma frase.

Não é preciso usar todos os 7 blocos em todo documento — normalmente 4-6
achados bem escolhidos (um por bloco que rendeu algo genuinamente
interessante) formam um documento melhor do que sete seções obrigatórias
com achados fracos. Priorize o que muda uma decisão real do leitor.
