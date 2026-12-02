"""Unit tests for the traceability helpers (written first, TDD cycle 1)."""

from tooling.traceability import coverage_summary

CASES = {"CT01": "Criar projeto", "CT02": "Recusar duplicado", "CT03": "Criar tarefa"}


def entry(*trace, outcome="passed"):
    return {"id": "functional/api/test_x.py::test_" + "_".join(trace), "trace": list(trace), "outcome": outcome}


def test_all_cases_covered_returns_full_ratio():
    results = {"API": [entry("CT01", "CT02"), entry("CT03")]}

    summary = coverage_summary(results, CASES)

    assert summary["covered"] == 3
    assert summary["total"] == 3
    assert summary["missing"] == []


def test_uncovered_case_is_reported_as_missing():
    results = {"API": [entry("CT01")], "UI": [entry("CT03")]}

    summary = coverage_summary(results, CASES)

    assert summary["covered"] == 2
    assert summary["missing"] == ["CT02"]


def test_failed_test_does_not_count_as_coverage():
    results = {"API": [entry("CT01"), entry("CT02", outcome="failed"), entry("CT03")]}

    summary = coverage_summary(results, CASES)

    assert summary["covered"] == 2
    assert summary["missing"] == ["CT02"]


def test_trace_ids_outside_the_catalog_are_ignored():
    results = {"API": [entry("CT01", "NEW-01", "RF01")]}

    summary = coverage_summary(results, CASES)

    assert summary["covered"] == 1


def test_short_name_strips_path_and_browser_suffix():
    from tooling.traceability import short_name

    assert short_name("functional/ui/test_a.py::test_flow[chromium]") == "test_flow"
    assert short_name("functional/api/test_b.py::test_limit[2-400]") == "test_limit[2-400]"


def test_short_name_keeps_class_prefix_when_present():
    from tooling.traceability import short_name

    assert short_name("functional/api/test_c.py::TestGroup::test_case") == "TestGroup::test_case"


def test_short_name_accepts_ids_without_separator():
    from tooling.traceability import short_name

    assert short_name("test_plain[chromium]") == "test_plain"
