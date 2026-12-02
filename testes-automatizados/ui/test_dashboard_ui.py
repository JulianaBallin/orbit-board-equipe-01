"""UI flow 4: dashboard indicators and theme preference."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect


def stat_value(page: Page, label: str):
    return page.locator("article.stat-card").filter(has=page.get_by_text(label, exact=True)).locator("strong")


@pytest.mark.trace("CT30", "RF08")
def test_dashboard_indicators_match_the_api(page: Page, base_url, api, workspace, shot):
    workspace.task(workspace.project()["id"], status="Done")
    data = api.get("/api/dashboard").json()

    page.goto(f"{base_url}/dashboard")

    expect(page.get_by_role("heading", name="Visão geral")).to_be_visible()
    expect(stat_value(page, "Projetos")).to_have_text(str(data["totalProjects"]))
    expect(stat_value(page, "Tarefas")).to_have_text(str(data["totalTasks"]))
    expect(stat_value(page, "Concluídas")).to_have_text(str(data["completedTasks"]))
    expect(stat_value(page, "Atrasadas")).to_have_text(str(data["overdueTasks"]))
    shot("UI-04_dashboard_indicadores")


@pytest.mark.trace("NEW-15", "RF08")
def test_theme_toggle_persists_after_reload(page: Page, base_url, shot):
    page.goto(f"{base_url}/dashboard")

    page.get_by_role("button", name="Alterar para o tema escuro").click()
    expect(page.get_by_role("button", name="Alterar para o tema claro")).to_be_visible()
    shot("UI-04_tema_escuro")
    page.reload()

    expect(page.get_by_role("button", name="Alterar para o tema claro")).to_be_visible()
