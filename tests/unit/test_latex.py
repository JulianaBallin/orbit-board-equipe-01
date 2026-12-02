"""Unit tests for the LaTeX escaping helpers (written first, TDD cycle 2)."""

import pytest

from tooling.latex import escape, status_cell


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("plain text", "plain text"),
        ("a&b", r"a\&b"),
        ("100%", r"100\%"),
        ("#1", r"\#1"),
        ("$5", r"\$5"),
        ("{x}", r"\{x\}"),
        ("a~b", r"a\textasciitilde{}b"),
        ("a^b", r"a\textasciicircum{}b"),
        ("back\\slash", r"back\textbackslash{}slash"),
    ],
)
def test_escape_special_characters(raw, expected):
    assert escape(raw) == expected


def test_underscore_becomes_breakable_escape():
    assert escape("test_name") == r"test\_\allowbreak{}name"


def test_escape_does_not_double_escape_braces_added_by_backslash_rule():
    assert escape("\\") == r"\textbackslash{}"


def test_status_cell_for_passed_and_failed():
    assert status_cell("passed") == r"\vpass"
    assert status_cell("failed") == r"\vfail"


def test_status_cell_treats_skipped_as_failure_to_stay_conservative():
    assert status_cell("skipped") == r"\vfail"
