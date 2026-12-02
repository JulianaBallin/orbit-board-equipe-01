"""UI flow 3: team management (register, duplicated email, referential integrity)."""

from __future__ import annotations

import uuid

import pytest
from playwright.sync_api import Page, expect


def member_card(page: Page, name: str):
    return page.locator("article.member-card").filter(has=page.get_by_role("heading", name=name, exact=True))


def fill_member_form(page: Page, name: str, email: str, role: str = "Quality Analyst") -> None:
    page.get_by_label("Nome", exact=True).fill(name)
    page.get_by_label("Cargo").select_option(role)
    page.get_by_label("Email").fill(email)


@pytest.mark.trace("CT07", "RF03")
def test_user_registers_member_and_sees_generated_initials(page: Page, base_url, workspace, shot):
    token = uuid.uuid4().hex[:8]
    name, email = f"Renata Vasconcelos{token}", f"renata.{token}@example.com"
    page.goto(f"{base_url}/team")

    page.get_by_role("button", name="Novo colaborador").click()
    fill_member_form(page, name, email, "Backend Developer")
    shot("UI-03_colaborador_formulario_preenchido")
    with page.expect_response(lambda r: r.url.endswith("/api/team-members") and r.request.method == "POST") as created:
        page.get_by_role("button", name="Cadastrar colaborador").click()
    workspace.members.append(created.value.json()["id"])

    assert created.value.status == 201
    expect(page).to_have_url(f"{base_url}/team")
    card = member_card(page, name)
    expect(card).to_be_visible()
    expect(card.locator(".avatar")).to_have_text("RV")
    expect(card).to_contain_text("Backend Developer")
    expect(card).to_contain_text(email)
    shot("UI-03_colaborador_cadastrado")


@pytest.mark.negative
@pytest.mark.trace("CT08", "RF03", "RF09")
def test_duplicate_email_is_rejected_with_message(page: Page, base_url, workspace, shot):
    existing = workspace.member()
    page.goto(f"{base_url}/team/new")

    fill_member_form(page, "Outra Pessoa Teste", existing["email"].upper())
    page.get_by_role("button", name="Cadastrar colaborador").click()

    alert = page.get_by_role("alert")
    expect(alert).to_contain_text("Não foi possível cadastrar o colaborador.")
    expect(alert).to_contain_text("Já existe um integrante com esse email.")
    expect(page).to_have_url(f"{base_url}/team/new")
    shot("UI-03_email_duplicado_erro")


@pytest.mark.negative
@pytest.mark.trace("CT25", "CT26", "CT27", "RF04")
def test_delete_is_blocked_for_member_linked_to_project_and_task(page: Page, base_url, workspace, shot):
    member = workspace.member()
    project = workspace.project(owner_id=member["id"])
    workspace.task(project["id"], assigneeId=member["id"])
    page.goto(f"{base_url}/team")

    member_card(page, member["name"]).get_by_role("button", name="Excluir").click()
    page.get_by_role("alertdialog").get_by_role("button", name="Excluir colaborador").click()

    alert = page.get_by_role("alert")
    expect(alert).to_contain_text("Não foi possível excluir o colaborador.")
    expect(alert).to_contain_text("1 projeto")
    expect(alert).to_contain_text("1 tarefa")
    expect(member_card(page, member["name"])).to_have_count(1)
    shot("UI-03_exclusao_bloqueada_por_vinculo")


@pytest.mark.trace("CT28", "RF04")
def test_user_deletes_member_without_links(page: Page, base_url, workspace, shot):
    member = workspace.member()
    page.goto(f"{base_url}/team")

    member_card(page, member["name"]).get_by_role("button", name="Excluir").click()
    shot("UI-03_confirmacao_exclusao_colaborador")
    page.get_by_role("alertdialog").get_by_role("button", name="Excluir colaborador").click()

    expect(page.get_by_text("Colaborador excluído.")).to_be_visible()
    expect(member_card(page, member["name"])).to_have_count(0)
    shot("UI-03_colaborador_excluido")
