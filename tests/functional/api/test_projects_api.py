"""Functional tests for /api/projects (status, body and error scenarios)."""

from __future__ import annotations

import uuid
from datetime import date

import pytest

from support.api_client import unique

PROJECT_FIELDS = {"id", "name", "description", "status", "startDate", "dueDate", "ownerId",
                  "ownerName", "totalTasks", "completedTasks", "createdAt"}


def payload(owner_id: str, **overrides):
    today = date.today().isoformat()
    return {
        "name": unique("Projeto API"),
        "description": "Projeto usado para validar o fluxo completo da API.",
        "status": "Active",
        "startDate": today,
        "dueDate": None,
        "ownerId": owner_id,
    } | overrides


@pytest.mark.trace("CT01", "RF01")
def test_create_project_returns_201_and_persists(api, workspace):
    owner = workspace.member()
    body = payload(owner["id"])

    response = api.post("/api/projects", body)
    assert response.status_code == 201
    created = response.json()
    workspace.projects.append(created["id"])

    assert PROJECT_FIELDS <= created.keys()
    assert created["name"] == body["name"]
    assert created["status"] == "Active"
    assert created["ownerName"] == owner["name"]
    assert (created["totalTasks"], created["completedTasks"]) == (0, 0)
    assert response.headers["Location"].endswith(created["id"])

    fetched = api.get(f"/api/projects/{created['id']}")
    assert fetched.status_code == 200
    assert fetched.json() == created


@pytest.mark.negative
@pytest.mark.trace("CT02", "RF01", "RF09")
def test_create_project_with_duplicate_name_ignoring_case_returns_409(api, workspace):
    existing = workspace.project()

    response = api.post("/api/projects", payload(existing["ownerId"], name=existing["name"].upper()))

    assert response.status_code == 409
    assert "detail" in response.json()


@pytest.mark.trace("CT09", "CT10", "CT11", "CT12", "CT13", "CT14", "RF01")
@pytest.mark.parametrize(
    ("length", "expected"),
    [
        pytest.param(2, 400, marks=pytest.mark.negative),
        (3, 201),
        (4, 201),
        (79, 201),
        (80, 201),
        pytest.param(81, 400, marks=pytest.mark.negative),
    ],
    ids=lambda value: str(value),
)
def test_project_name_length_boundaries(api, workspace, length, expected):
    owner = workspace.member()
    # Unique letter prefix keeps boundary names distinct without changing their length.
    name = (uuid.uuid4().hex[:length]).upper().ljust(length, "A")[:length]

    response = api.post("/api/projects", payload(owner["id"], name=name))

    assert response.status_code == expected, response.text
    if expected == 201:
        workspace.projects.append(response.json()["id"])
        assert response.json()["name"] == name
    else:
        assert "Name" in response.json()["errors"]


@pytest.mark.negative
@pytest.mark.trace("NEW-01", "RF01")
def test_create_project_with_due_date_before_start_returns_400(api, workspace):
    owner = workspace.member()

    response = api.post("/api/projects", payload(owner["id"], startDate="2026-12-10", dueDate="2026-12-01"))

    assert response.status_code == 400
    assert "detail" in response.json() or "errors" in response.json()


@pytest.mark.negative
@pytest.mark.trace("NEW-02", "RF01")
def test_create_project_with_unknown_owner_returns_400(api):
    response = api.post("/api/projects", payload(str(uuid.uuid4())))

    assert response.status_code == 400
    assert response.json()["detail"] == "O integrante informado não existe."


@pytest.mark.trace("NEW-03", "RF01")
def test_list_projects_returns_array_with_seed_data(api):
    response = api.get("/api/projects")

    assert response.status_code == 200
    projects = response.json()
    assert isinstance(projects, list) and projects
    assert PROJECT_FIELDS <= projects[0].keys()


@pytest.mark.trace("NEW-04", "RF01")
def test_update_project_changes_fields(api, workspace):
    project = workspace.project()
    new_name = unique("Projeto Atualizado")

    response = api.put(f"/api/projects/{project['id']}", {
        "name": new_name, "description": "Descricao atualizada pela suite automatizada.",
        "status": "OnHold", "startDate": project["startDate"], "dueDate": project["dueDate"],
        "ownerId": project["ownerId"],
    })

    assert response.status_code == 200
    updated = response.json()
    assert (updated["name"], updated["status"]) == (new_name, "OnHold")
    assert api.get(f"/api/projects/{project['id']}").json()["name"] == new_name


@pytest.mark.negative
@pytest.mark.trace("CT21", "RF02")
def test_delete_project_with_pending_task_returns_409_and_keeps_data(api, workspace):
    project = workspace.project()
    workspace.task(project["id"], status="InProgress")

    response = api.delete(f"/api/projects/{project['id']}")

    assert response.status_code == 409
    assert "não concluída" in response.json()["detail"]
    assert api.get(f"/api/projects/{project['id']}").status_code == 200


@pytest.mark.trace("CT22", "RF02", "RF06")
def test_delete_project_with_only_done_tasks_removes_tasks_in_cascade(api, workspace):
    project = workspace.project()
    task = workspace.task(project["id"], status="Done")

    response = api.delete(f"/api/projects/{project['id']}")

    assert response.status_code == 204
    assert api.get(f"/api/projects/{project['id']}").status_code == 404
    assert api.get(f"/api/tasks/{task['id']}").status_code == 404


@pytest.mark.trace("CT23", "RF02")
def test_delete_project_without_tasks_returns_204(api, workspace):
    project = workspace.project()

    response = api.delete(f"/api/projects/{project['id']}")

    assert response.status_code == 204
    assert response.content == b""
    assert api.get(f"/api/projects/{project['id']}").status_code == 404


@pytest.mark.negative
@pytest.mark.trace("CT24", "RF02", "RF09")
def test_delete_unknown_project_returns_404(api):
    response = api.delete(f"/api/projects/{uuid.uuid4()}")

    assert response.status_code == 404
    assert "detail" in response.json()
