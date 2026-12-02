"""Consistency checks for the manual case catalog."""

from tooling.catalog import MANUAL_CASES, NEW_REQUIREMENTS


def test_catalog_has_the_thirty_manual_cases_in_order():
    assert list(MANUAL_CASES) == [f"CT{number:02d}" for number in range(1, 31)]


def test_every_case_has_a_description():
    assert all(text.strip() for text in MANUAL_CASES.values())


def test_new_requirement_ids_are_sequential():
    assert list(NEW_REQUIREMENTS) == [f"NEW-{number:02d}" for number in range(1, len(NEW_REQUIREMENTS) + 1)]
