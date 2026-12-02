"""Traceability helpers: which manual cases are covered by passing automated tests."""

from __future__ import annotations

import re


def coverage_summary(results: dict[str, list[dict]], cases: dict[str, str]) -> dict:
    """Return how many catalog cases are covered by at least one passing test."""
    covered_ids = set()
    for entries in results.values():
        for entry in entries:
            if entry["outcome"] == "passed":
                covered_ids.update(entry["trace"])
    missing = [case for case in cases if case not in covered_ids]
    return {"covered": len(cases) - len(missing), "total": len(cases), "missing": missing}


def short_name(nodeid: str) -> str:
    """Return the test name without the file path and the browser suffix."""
    return re.sub(r"\[chromium\]$", "", nodeid.split("::", 1)[-1])
