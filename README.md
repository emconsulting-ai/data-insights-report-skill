# Data Insights Report Skill

> Analisa uma base tabular (xlsx/csv/tsv) e produz um documento analítico (.docx) com os principais insights para decisores.

**Análise de dados · Relatório executivo** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* Analyzes a tabular dataset (xlsx/csv/tsv) and produces a decision-ready .docx report with the key insights.

## O que faz

- Análise exploratória automatizada (`scripts/exploratory_analysis.py`)
- Framework analítico: do dado ao achado, do achado à implicação de negócio
- Estrutura padrão do documento em `references/estrutura-documento.md`

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça a tarefa em linguagem natural; a skill é acionada pela descrição no `SKILL.md`.

Os scripts também rodam isoladamente; veja o `SKILL.md` para os comandos e dependências.

## Arquivos

- `SKILL.md`
- `references/estrutura-documento.md`
- `references/framework-analitico.md`
- `scripts/exploratory_analysis.py`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente está incluído. Substitua os campos de exemplo (`Seu Nome`, `Sua Empresa`, `CLIENTE EXEMPLO`) pelos seus.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar esta skill para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
