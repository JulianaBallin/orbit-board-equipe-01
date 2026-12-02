"""Build the traceability matrix (test -> manual case or requirement) from the run results."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tooling.catalog import MANUAL_CASES, NEW_REQUIREMENTS  # noqa: E402
from tooling.traceability import coverage_summary, short_name  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "evidencias"

ICON = {"passed": "Aprovado", "failed": "Reprovado", "skipped": "Ignorado"}


def load(suite: str) -> list[dict]:
    path = EVIDENCE / suite / "resultados.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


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
            lines.append(f"| `{short_name(entry['id'])}` | `{file_name}` | {', '.join(entry['trace'])} | {kind} | "
                         f"{ICON.get(entry['outcome'], entry['outcome'])} |")
        lines.append("")

    summary = coverage_summary(results, MANUAL_CASES)
    lines += ["## Cobertura dos casos manuais da Entrega 1", "",
              "| Caso | Descrição | Coberto por |", "|---|---|---|"]
    for case, description in MANUAL_CASES.items():
        owners = sorted({f"{suite}: {short_name(e['id'])}" for suite, es in results.items() for e in es if case in e["trace"]})
        lines.append(f"| {case} | {description} | {'<br>'.join(f'`{o}`' for o in owners) or 'Não automatizado'} |")
    lines += ["", f"Casos manuais automatizados: **{summary["covered"]} de {summary["total"]}**.", "",
              "## Testes sem caso manual (novos requisitos)", "", "| ID | Requisito | Coberto por |", "|---|---|---|"]
    for case, description in NEW_REQUIREMENTS.items():
        owners = sorted({f"{suite}: {short_name(e['id'])}" for suite, es in results.items() for e in es if case in e["trace"]})
        lines.append(f"| {case} | {description} | {'<br>'.join(f'`{o}`' for o in owners) or '-'} |")
    lines.append("")

    (ROOT / "RASTREABILIDADE.md").write_text("\n".join(lines), encoding="utf-8")
    totals = {s: (sum(e['outcome'] == 'passed' for e in es), len(es)) for s, es in results.items()}
    print(f"RASTREABILIDADE.md gerado. Aprovados/total: {totals}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
