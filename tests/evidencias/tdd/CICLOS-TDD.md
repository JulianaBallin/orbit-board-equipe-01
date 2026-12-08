# Evidência de TDD (red, green, refactor)

Duas funcionalidades das ferramentas de teste foram desenvolvidas com o ciclo completo, e cada etapa é um commit separado no histórico da branch `main`. Para conferir: `git log --oneline --follow -- tests/unit/test_traceability.py`
`git log --oneline --follow -- tests/unit/test_latex.py`.

## Ciclo 1: resumo de cobertura da rastreabilidade (`tooling.traceability.coverage_summary`)

| Etapa | Commit | O que aconteceu | Resultado observado |
| --- | --- | --- | --- |
| Red | `3fb58dd` | Testes escritos antes da função: cobertura total, caso faltante, teste reprovado não conta, ids fora do catálogo são ignorados | `ModuleNotFoundError: No module named 'tooling.traceability'` (1 erro de coleta) |
| Green | `379c8ad` | Implementação mínima de `coverage_summary` | 4 testes aprovados |
| Refactor | `74bdff3` | Catálogo de casos e `short_name` movidos para o pacote `tooling`, scripts passam a reutilizá-los | 4 testes aprovados e `RASTREABILIDADE.md` idêntico ao anterior |

## Ciclo 2: escape de LaTeX e células de status (`tooling.latex`)

O gerador do relatório escapava só `_`, `&`, `%` e `#`. Os testes escritos primeiro exigem também `$`, `{`, `}`, `~`, `^` e `\`, sem duplo escape.

| Etapa | Commit | O que aconteceu | Resultado observado |
| --- | --- | --- | --- |
| Red | `13b1bec` | Testes parametrizados para cada caractere especial, para o `_` quebrável e para as células de status | Erro de coleta: módulo `tooling.latex` inexistente |
| Green | `8dfd915` | `escape` com substituição em uma única passada e `status_cell` | 17 testes aprovados |
| Refactor | `3ce3c70` | O gerador de tabelas do relatório passa a usar `tooling.latex` e remove a cópia local | 17 testes aprovados e tabelas geradas sem alteração |

## Reprodução

```bash
make tests-unit-python   # roda os testes de unidade com cobertura
git show 3fb58dd --stat  # etapa red do ciclo 1
git show 13b1bec --stat  # etapa red do ciclo 2
```
