"""Fixtures and reporting hooks shared by the API and UI suites."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from support.api_client import API_URL, UI_URL, OrbitBoardApi, Workspace

ROOT = Path(__file__).parent
EVIDENCE_DIR = ROOT / "evidencias"
SCREENSHOT_DIR = EVIDENCE_DIR / "ui" / "capturas"
_results: dict[str, dict] = {}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Tag tests with the suite marker based on their folder."""
    for item in items:
        folder = Path(str(item.fspath)).parent.name
        if folder in {"api", "ui"}:
            item.add_marker(getattr(pytest.mark, folder))


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Collect outcome and traceability data for the generated matrix."""
    outcome = yield
    report = outcome.get_result()
    if "functional/" not in item.nodeid:
        return
    if report.when == "call" or (report.when == "setup" and report.skipped):
        trace_marker = item.get_closest_marker("trace")
        _results[item.nodeid] = {
            "id": item.nodeid,
            "name": item.name,
            "suite": "UI" if "/ui/" in item.nodeid or item.nodeid.startswith("ui/") else "API",
            "outcome": report.outcome,
            "duration": round(report.duration, 3),
            "trace": list(trace_marker.args) if trace_marker else [],
            "negative": item.get_closest_marker("negative") is not None,
        }
    if report.when == "call" and hasattr(item, "funcargs") and "page" in item.funcargs:
        page = item.funcargs["page"]
        final_dir = SCREENSHOT_DIR / "finais"
        final_dir.mkdir(parents=True, exist_ok=True)
        slug = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item.name)
        try:
            page.screenshot(path=str(final_dir / f"{slug}.png"), full_page=True)
        except Exception:  # noqa: BLE001 - screenshots must never fail a test
            pass


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Persist per-test results so scripts can build the traceability matrix."""
    if not _results:
        return
    for suite in {entry["suite"] for entry in _results.values()}:
        entries = [entry for entry in _results.values() if entry["suite"] == suite]
        target_dir = EVIDENCE_DIR / suite.lower()
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / "resultados.json"
        target.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")


@pytest.fixture(scope="session")
def api() -> OrbitBoardApi:
    """HTTP client bound to the API under test; fails fast when it is down."""
    client = OrbitBoardApi(API_URL)
    health = client.get("/health")
    assert health.status_code == 200, f"API indisponivel em {API_URL}"
    return client


@pytest.fixture
def workspace(api: OrbitBoardApi):
    """Isolated data factory with automatic cleanup."""
    ws = Workspace(api)
    yield ws
    ws.cleanup()


@pytest.fixture(scope="session")
def base_url() -> str:
    return UI_URL


@pytest.fixture
def shot(page):
    """Return a callable that stores a named step screenshot as evidence."""
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    def _shot(name: str) -> None:
        page.screenshot(path=str(SCREENSHOT_DIR / f"{name}.png"), full_page=True)

    return _shot


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1440, "height": 900}, "locale": "pt-BR"}
