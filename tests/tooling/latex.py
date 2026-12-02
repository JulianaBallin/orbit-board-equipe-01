"""Helpers to emit safe LaTeX for the generated report tables."""

from __future__ import annotations

_REPLACEMENTS = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "#": r"\#",
    "$": r"\$",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "_": r"\_\allowbreak{}",
}


def escape(text: str) -> str:
    """Escape LaTeX special characters in one pass, so replacements are never re-escaped."""
    return "".join(_REPLACEMENTS.get(char, char) for char in text)


def status_cell(outcome: str) -> str:
    """Return the colored status macro for a test outcome."""
    return r"\vpass" if outcome == "passed" else r"\vfail"
