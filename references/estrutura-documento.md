# Estrutura do documento analítico (.docx)

Use esta estrutura como padrão. Ajuste o número de seções ao número de
achados reais (ver framework-analitico.md) — não force um achado fraco só
para preencher uma seção.

```
[Capa/cabeçalho]
Título do documento
Subtítulo com o escopo (ex.: "Leitura de 9.439 páginas — cliques,
impressões e estrutura de conteúdo")
Data · para quem foi preparado

## Visão geral
2-3 frases: o que é a base (grão, período, fonte), tamanho (linhas x
colunas), e uma frase de contexto sobre por que essa leitura importa agora.

## Achados principais
Um bloco por achado (normalmente 4-6). Cada bloco://
### [Frase-título do achado, não "Achado 1"]
Texto corrido com o número exato que sustenta o achado, seguido da
implicação. Uma tabela pequena ou lista quando ajuda a comparar valores
(ex.: métricas por segmento) — não recriar a tabela inteira da planilha.

## Recomendações
Lista numerada, uma linha por recomendação, ligada explicitamente a um dos
achados acima ("Como o Achado 3 mostra que..."). Recomendações sem um
achado que as sustente não entram aqui — viram uma nota à parte, se muito
relevantes.

## Notas metodológicas (opcional, curto)
Qualquer limitação de dados que afete a leitura (ex.: "métricas de
engajamento cobrem só 17% das linhas — resultado enviesado para páginas com
sessão registrada"). Só inclua o que muda como o leitor deve interpretar os
números acima — não é o lugar para listar toda coluna com dado faltante.
```

## Convenções de escrita

- **Números sempre exatos**, calculados pelo `exploratory_analysis.py` ou
  por código equivalente — nunca arredondar mentalmente ou estimar "cerca
  de". Formato brasileiro: vírgula decimal, ponto de milhar (`1.939`,
  `1,87%`).
- **Título de cada achado é a conclusão, não o tema.** "O tráfego é uma
  cauda longa extrema" comunica mais que "Análise de distribuição de
  cliques".
- **Uma tabela por achado, no máximo**, e só quando comparar 3+ valores
  lado a lado for mais claro que a frase. Tabelas grandes copiadas da base
  bruta não são um achado — são um anexo, e não têm lugar no corpo do
  documento.
- **Evite adjetivos sem número ao lado** ("desempenho ruim", "volume alto")
  — sempre ancorar no dado ("61,5% das páginas sem nenhum clique").

## Formatação (.docx)

Siga a skill `docx` para a mecânica de criação (fontes profissionais,
tabelas, cabeçalhos). Por padrão, use formatação limpa e profissional —
fonte padrão do documento, títulos em negrito, sem cor de marca aplicada.

Só aplique a paleta de marca da movimento.ai (verde/preto, ver
`movimento-ai-proposta`) se o usuário pedir explicitamente um documento "no
padrão movimento.ai" ou equivalente — este documento analítico é, por
padrão, agnóstico de marca porque também pode ser preparado para leitura de
um cliente final.
