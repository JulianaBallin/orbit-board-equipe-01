"""UI flow 1: project portfolio (create, duplicate rejection, delete rules)."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from support.api_client import unique


def open_projects(page: Page, base_url: str) -> None:
    page.goto(f"{base_url}/projects")
    expect(page.get_by_role("heading", name="Projetos", level=2)).to_be_visible()


def project_card(page: Page, name: str):
    return page.locator("article.project-card").filter(has=page.get_by_role("heading", name=name, exact=True))


def fill_project_form(page: Page, name: str, owner: str) -> None:
    page.get_by_label("Nome", exact=True).fill(name)
    page.get_by_label("Descrição").fill("Projeto criado pelo teste de interface automatizado.")
    page.get_by_label("Status").select_option("Active")
    page.get_by_label("Responsável").select_option(label=owner)



@pytest.mark.trace("CT01", "RF01")
def test_user_creates_project_and_sees_it_listed(page: Page, base_url, workspace, shot):
    owner = workspace.member()
    name = unique("Projeto UI")
    open_projects(page, base_url)

    page.get_by_role("button", name="Novo projeto").click()
    expect(page.get_by_role("heading", name="Novo projeto")).to_be_visible()
    fill_project_form(page, name, owner["name"])
    shot("UI-01_projeto_formulario_preenchido")
    with page.expect_response(lambda r: r.url.endswith("/api/projects") and r.request.method == "POST") as created:
        page.get_by_role("button", name="Salvar projeto").click()
    workspace.projects.append(created.value.json()["id"])

    assert created.value.status == 201
    expect(page).to_have_url(f"{base_url}/projects")
    card = project_card(page, name)
    expect(card).to_be_visible()
    expect(card).to_contain_text(f"Responsável: {owner['name']}")
    expect(card).to_contain_text("0/0 tarefas concluídas")
    shot("UI-01_projeto_criado_na_lista")


@pytest.mark.negative
@pytest.mark.trace("CT02", "RF01", "RF09")
def test_user_cannot_create_duplicate_project_name(page: Page, base_url, workspace, shot):
    existing = workspace.project()
    page.goto(f"{base_url}/projects/new")

    fill_project_form(page, existing["name"].upper(), existing["ownerName"])
    page.get_by_role("button", name="Salvar projeto").click()

    alert = page.get_by_role("alert")
    expect(alert).to_contain_text("Não foi possível salvar o projeto.")
    expect(alert).to_contain_text("Já existe um projeto com esse nome.")
    expect(page).to_have_url(f"{base_url}/projects/new")
    shot("UI-01_projeto_duplicado_erro")


@pytest.mark.negative
@pytest.mark.trace("CT21", "RF02")
def test_delete_is_blocked_for_project_with_pending_task(page: Page, base_url, workspace, shot):
    project = workspace.project()
    workspace.task(project["id"], status="InProgress")
    open_projects(page, base_url)

    delete_button = project_card(page, project["name"]).get_by_role("button", name="Excluir")

    expect(delete_button).to_be_disabled()
    expect(delete_button).to_have_attribute("title", "Conclua todas as tarefas do projeto para poder excluí-lo.")
    shot("UI-01_exclusao_bloqueada_projeto_pendente")


@pytest.mark.trace("CT23", "RF02")
def test_user_deletes_project_without_tasks_after_confirmation(page: Page, base_url, workspace, shot):
    project = workspace.project()
    open_projects(page, base_url)

    project_card(page, project["name"]).get_by_role("button", name="Excluir").click()
    dialog = page.get_by_role("alertdialog")
    expect(dialog).to_contain_text(f"Tem certeza que deseja excluir o projeto “{project['name']}”?")
    shot("UI-01_confirmacao_exclusao_projeto")
    dialog.get_by_role("button", name="Excluir projeto").click()

    expect(page.get_by_text("Projeto excluído.")).to_be_visible()
    expect(project_card(page, project["name"])).to_have_count(0)
    shot("UI-01_projeto_excluido")
