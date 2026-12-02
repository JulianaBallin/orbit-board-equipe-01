"""UI flow 2: task lifecycle (create, move between statuses, history, filters)."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from support.api_client import unique


def task_card(page: Page, title: str):
    return page.locator("article.task-card").filter(has=page.get_by_role("heading", name=title, exact=True))


def column(page: Page, label: str):
    return page.get_by_label(f"Coluna {label}")


@pytest.mark.trace("CT03", "RF05", "RF06")
def test_user_creates_task_that_starts_in_backlog(page: Page, base_url, workspace, shot):
    project = workspace.project()
    title = unique("Tarefa UI")
    page.goto(f"{base_url}/tasks/new")

    page.get_by_label("Título").fill(title)
    page.get_by_label("Descrição").fill("Tarefa criada pelo teste de interface.")
    page.get_by_label("Projeto").select_option(label=project["name"])
    page.get_by_label("Responsável").select_option("")
    page.get_by_label("Prioridade").select_option("High")
    page.get_by_label("Estimativa (horas)").fill("6")
    shot("UI-02_tarefa_formulario_preenchido")
    with page.expect_response(lambda r: r.url.endswith("/api/tasks") and r.request.method == "POST") as created:
        page.get_by_role("button", name="Salvar tarefa").click()
    workspace.tasks.append(created.value.json()["id"])

    assert created.value.status == 201
    expect(page).to_have_url(f"{base_url}/tasks")
    card = task_card(page, title)
    expect(column(page, "Backlog").locator("article.task-card").filter(has_text=title)).to_have_count(1)
    expect(card).to_contain_text("Sem responsável")
    expect(card).to_contain_text("6h estimadas")
    shot("UI-02_tarefa_criada_no_quadro")


@pytest.mark.trace("CT29", "RF06")
def test_status_change_moves_card_and_records_history(page: Page, base_url, workspace, shot):
    project = workspace.project()
    task = workspace.task(project["id"])
    page.goto(f"{base_url}/tasks")
    page.get_by_placeholder("Buscar por título ou descrição").fill(task["title"])
    card = task_card(page, task["title"])

    with page.expect_response(lambda r: r.url.endswith("/status") and r.request.method == "PATCH") as patched:
        card.get_by_label("Mover para").select_option("InProgress")

    assert patched.value.status == 200
    expect(column(page, "Em andamento").locator("article.task-card").filter(has_text=task["title"])).to_have_count(1)
    expect(column(page, "Backlog").locator("article.task-card").filter(has_text=task["title"])).to_have_count(0)
    task_card(page, task["title"]).get_by_role("button", name="Histórico").click()
    modal = page.get_by_role("dialog")
    expect(modal).to_be_visible()
    expect(modal).to_contain_text("Backlog")
    expect(modal).to_contain_text("Em andamento")
    shot("UI-02_historico_de_status")


@pytest.mark.trace("NEW-08", "RF06")
def test_user_drags_card_to_another_column(page: Page, base_url, workspace, shot):
    project = workspace.project()
    task = workspace.task(project["id"])
    page.goto(f"{base_url}/tasks")
    page.get_by_placeholder("Buscar por título ou descrição").fill(task["title"])
    source = task_card(page, task["title"]).locator("h4")
    target = column(page, "Revisão") if column(page, "Revisão").count() else column(page, "Em revisão")

    source.hover()
    box_from, box_to = source.bounding_box(), target.bounding_box()
    page.mouse.down()
    page.mouse.move(box_from["x"] + 20, box_from["y"] + 20, steps=5)
    page.mouse.move(box_to["x"] + box_to["width"] / 2, box_to["y"] + 120, steps=15)
    with page.expect_response(lambda r: r.url.endswith("/position") and r.request.method == "PATCH") as moved:
        page.mouse.up()

    assert moved.value.status == 200
    assert moved.value.json()["status"] == "Review"
    expect(target.locator("article.task-card").filter(has_text=task["title"])).to_have_count(1)
    shot("UI-02_cartao_arrastado_para_revisao")


@pytest.mark.trace("CT05", "CT06", "RF07")
def test_filters_narrow_the_list_and_show_empty_state(page: Page, base_url, workspace, shot):
    project = workspace.project()
    match = workspace.task(project["id"], priority="Critical", status="Review")
    other = workspace.task(project["id"], priority="Low", status="Review")
    page.goto(f"{base_url}/tasks")

    page.locator("select[name=projectId]").select_option(label=project["name"])
    page.locator("select[name=priority]").select_option("Critical")

    expect(task_card(page, match["title"])).to_be_visible()
    expect(task_card(page, other["title"])).to_have_count(0)
    shot("UI-02_filtro_projeto_e_prioridade")

    page.locator("select[name=status]").select_option("Done")
    expect(page.locator("article.task-card")).to_have_count(0)
    expect(page.get_by_text("Nenhuma demanda neste estágio.").first).to_be_visible()
    shot("UI-02_filtro_sem_resultados")


@pytest.mark.trace("NEW-10", "RF05")
def test_user_deletes_task_after_confirmation_and_can_cancel(page: Page, base_url, workspace, shot):
    task = workspace.task(workspace.project()["id"])
    page.goto(f"{base_url}/tasks")
    page.get_by_placeholder("Buscar por título ou descrição").fill(task["title"])

    task_card(page, task["title"]).get_by_role("button", name="Excluir").click()
    page.get_by_role("alertdialog").get_by_role("button", name="Cancelar").click()
    expect(task_card(page, task["title"])).to_have_count(1)

    task_card(page, task["title"]).get_by_role("button", name="Excluir").click()
    page.get_by_role("alertdialog").get_by_role("button", name="Excluir tarefa").click()

    expect(page.get_by_text("Tarefa excluída.")).to_be_visible()
    expect(task_card(page, task["title"])).to_have_count(0)
    shot("UI-02_tarefa_excluida")
