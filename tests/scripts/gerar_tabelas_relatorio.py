"""Generate LaTeX tables (traceability and results) for the report from the run results."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tooling.catalog import MANUAL_CASES, NEW_REQUIREMENTS  # noqa: E402
from tooling.traceability import short_name as short  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EVID = ROOT / "evidencias"


def esc(text: str) -> str:
    return (text.replace("\\", r"\textbackslash{}").replace("_", r"\_\allowbreak{}")
            .replace("&", r"\&").replace("%", r"\%").replace("#", r"\#"))


def load(suite: str) -> list[dict]:
    return json.loads((EVID / suite / "resultados.json").read_text(encoding="utf-8"))


def status_cell(outcome: str) -> str:
    return r"\vpass" if outcome == "passed" else r"\vfail"


def suite_table(suite: str, entries: list[dict]) -> str:
    rows = []
    for entry in sorted(entries, key=lambda e: e["id"]):
        kind = "Negativo" if entry["negative"] else "Positivo"
        rows.append(rf"\texttt{{\scriptsize {esc(short(entry['id']))}}} & {esc(', '.join(entry['trace']))} & "
                    rf"{kind} & {entry["duration"] * 1000:.0f} & {status_cell(entry['outcome'])} \\")
    return (r"\begin{longtable}{@{}p{7.4cm}p{3.2cm}p{1.6cm}p{1.1cm}p{1.6cm}@{}}" "\n"
            r"\rowcolor{TukanoBlack}\tablehead{Teste} & \tablehead{Casos ou requisitos} & \tablehead{Tipo} & "
            r"\tablehead{ms} & \tablehead{Resultado} \\" "\n\\endhead\n" + "\n".join(rows) + "\n\\end{longtable}\n")


def coverage_table(results: dict[str, list[dict]]) -> str:
    rows = []
    for case, description in MANUAL_CASES.items():
        owners = sorted({f"{s}: {short(e['id'])}" for s, es in results.items() for e in es if case in e["trace"]})
        shown = owners[:2] + ([f"mais {len(owners) - 2}"] if len(owners) > 2 else [])
        rows.append(rf"\textbf{{{case}}} & {esc(description)} & \texttt{{\scriptsize {esc('; '.join(shown))}}} \\")
    return (r"\begin{longtable}{@{}p{1.3cm}p{6.2cm}p{7.4cm}@{}}" "\n"
            r"\rowcolor{TukanoBlack}\tablehead{Caso} & \tablehead{Descrição na Entrega 1} & \tablehead{Teste automatizado} \\"
            "\n\\endhead\n" + "\n".join(rows) + "\n\\end{longtable}\n")


def new_table(results: dict[str, list[dict]]) -> str:
    rows = []
    for case, description in NEW_REQUIREMENTS.items():
        owners = sorted({f"{s}: {short(e['id'])}" for s, es in results.items() for e in es if case in e["trace"]})
        rows.append(rf"\textbf{{{case}}} & {esc(description)} & \texttt{{\scriptsize {esc('; '.join(owners[:1]))}}} \\")
    return (r"\begin{longtable}{@{}p{1.5cm}p{6.2cm}p{7.2cm}@{}}" "\n"
            r"\rowcolor{TukanoBlack}\tablehead{ID} & \tablehead{Requisito} & \tablehead{Teste automatizado} \\"
            "\n\\endhead\n" + "\n".join(rows) + "\n\\end{longtable}\n")


def main() -> None:
    results = {"API": load("api"), "UI": load("ui")}
    out = ROOT / "relatorio" / "gerado"
    out.mkdir(exist_ok=True)
    (out / "tabela-api.tex").write_text(suite_table("API", results["API"]), encoding="utf-8")
    (out / "tabela-ui.tex").write_text(suite_table("UI", results["UI"]), encoding="utf-8")
    (out / "tabela-casos.tex").write_text(coverage_table(results), encoding="utf-8")
    (out / "tabela-novos.tex").write_text(new_table(results), encoding="utf-8")
    api, ui = results["API"], results["UI"]
    macros = {
        "ApiTotal": len(api), "ApiPassed": sum(e["outcome"] == "passed" for e in api),
        "UiTotal": len(ui), "UiPassed": sum(e["outcome"] == "passed" for e in ui),
        "ApiNeg": sum(e["negative"] for e in api), "UiNeg": sum(e["negative"] for e in ui),
    }
    (out / "numeros.tex").write_text("".join(rf"\newcommand{{\{k}}}{{{v}}}" "\n" for k, v in macros.items()),
                                     encoding="utf-8")
    print("Tabelas do relatório geradas em", out)


if __name__ == "__main__":
    main()
