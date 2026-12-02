"""Build the traceability matrix (test -> manual case or requirement) from the run results."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "evidencias"

MANUAL_CASES = {
    "CT01": "Criar projeto com todas as entradas válidas",
    "CT02": "Recusar nome de projeto duplicado ignorando caixa",
    "CT03": "Criar tarefa sem prazo e sem responsável",
    "CT04": "Recusar tarefa ligada a projeto inexistente",
    "CT05": "Retornar tarefa na interseção de filtros",
    "CT06": "Retornar lista vazia para combinação sem correspondência",
    "CT07": "Cadastrar integrante válido e gerar iniciais",
    "CT08": "Recusar email repetido ignorando caixa",
    "CT09": "Recusar nome de projeto com 2 caracteres",
    "CT10": "Aceitar nome de projeto com 3 caracteres",
    "CT11": "Aceitar nome de projeto com 4 caracteres",
    "CT12": "Aceitar nome de projeto com 79 caracteres",
    "CT13": "Aceitar nome de projeto com 80 caracteres",
    "CT14": "Recusar nome de projeto com 81 caracteres",
    "CT15": "Recusar estimativa de 0 horas",
    "CT16": "Aceitar estimativa de 1 hora",
    "CT17": "Aceitar estimativa de 2 horas",
    "CT18": "Aceitar estimativa de 199 horas",
    "CT19": "Aceitar estimativa de 200 horas",
    "CT20": "Recusar estimativa de 201 horas",
    "CT21": "Bloquear exclusão de projeto com tarefa pendente",
    "CT22": "Excluir projeto com tarefas concluídas em cascata",
    "CT23": "Excluir projeto sem tarefas",
    "CT24": "Responder ausência ao excluir projeto inexistente",
    "CT25": "Bloquear exclusão de integrante com dois tipos de vínculo",
    "CT26": "Bloquear exclusão de responsável por projeto sem tarefa",
    "CT27": "Bloquear exclusão de integrante atribuído somente a tarefa",
    "CT28": "Excluir integrante sem vínculos",
    "CT29": "Registrar somente transição real no histórico",
    "CT30": "Atualizar indicadores após criar tarefa atrasada",
}
NEW_REQUIREMENTS = {
    "NEW-01": "Prazo do projeto anterior ao início é rejeitado (RF01)",
    "NEW-02": "Projeto com responsável inexistente é rejeitado (RF01)",
    "NEW-03": "Listagem de projetos retorna a carga inicial (RF01)",
    "NEW-04": "Atualização de projeto (PUT) altera os campos (RF01)",
    "NEW-05": "Busca textual de tarefas ignora caixa (RF07)",
    "NEW-06": "Atualização de tarefa (PUT) altera os campos (RF05)",
    "NEW-07": "Status de tarefa inválido é rejeitado (RF06)",
    "NEW-08": "Mover tarefa de coluna e posição (PATCH position) (RF06)",
    "NEW-09": "Consulta de tarefa inexistente retorna 404 (RF09)",
    "NEW-10": "Exclusão de tarefa com confirmação (RF05)",
    "NEW-11": "Integrante com campo inválido é rejeitado (RF03)",
    "NEW-12": "Atualização de integrante preserva o próprio email (RF03)",
    "NEW-13": "Exclusão de integrante inexistente retorna 404 (RF04)",
    "NEW-14": "Health check informa serviço saudável (RF09)",
    "NEW-15": "Tema escuro persiste após recarregar (RF08)",
}
ICON = {"passed": "Aprovado", "failed": "Reprovado", "skipped": "Ignorado"}


def load(suite: str) -> list[dict]:
    path = EVIDENCE / f"resultados-{suite}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def short(nodeid: str) -> str:
    return re.sub(r"\[chromium\]$", "", nodeid.split("::", 1)[-1])


def main() -> int:
    results = {"API": load("api"), "UI": load("ui")}
    lines = ["# Matriz de rastreabilidade", "",
             "Gerada por `scripts/gerar_rastreabilidade.py` a partir do último resultado de execução.", ""]
    for suite, entries in results.items():
        lines += [f"## Suíte {suite}", "",
                  "| Teste automatizado | Arquivo | Casos manuais ou requisitos | Tipo | Resultado |",
                  "|---|---|---|---|---|"]
        for entry in sorted(entries, key=lambda e: e["id"]):
            file_name = entry["id"].split("::", 1)[0]
            kind = "Negativo" if entry["negative"] else "Positivo"
            lines.append(f"| `{short(entry['id'])}` | `{file_name}` | {', '.join(entry['trace'])} | {kind} | "
                         f"{ICON.get(entry['outcome'], entry['outcome'])} |")
        lines.append("")

    covered = {tid for entries in results.values() for e in entries for tid in e["trace"]}
    lines += ["## Cobertura dos casos manuais da Entrega 1", "",
              "| Caso | Descrição | Coberto por |", "|---|---|---|"]
    for case, description in MANUAL_CASES.items():
        owners = sorted({f"{suite}: {short(e['id'])}" for suite, es in results.items() for e in es if case in e["trace"]})
        lines.append(f"| {case} | {description} | {'<br>'.join(f'`{o}`' for o in owners) or 'Não automatizado'} |")
    lines += ["", f"Casos manuais automatizados: **{len(covered & set(MANUAL_CASES))} de {len(MANUAL_CASES)}**.", "",
              "## Testes sem caso manual (novos requisitos)", "", "| ID | Requisito | Coberto por |", "|---|---|---|"]
    for case, description in NEW_REQUIREMENTS.items():
        owners = sorted({f"{suite}: {short(e['id'])}" for suite, es in results.items() for e in es if case in e["trace"]})
        lines.append(f"| {case} | {description} | {'<br>'.join(f'`{o}`' for o in owners) or '-'} |")
    lines.append("")

    (ROOT / "RASTREABILIDADE.md").write_text("\n".join(lines), encoding="utf-8")
    totals = {s: (sum(e['outcome'] == 'passed' for e in es), len(es)) for s, es in results.items()}
    print(f"RASTREABILIDADE.md gerado. Aprovados/total: {totals}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
