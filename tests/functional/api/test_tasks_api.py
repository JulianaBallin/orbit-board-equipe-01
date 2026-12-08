"""Functional tests for /api/tasks (CRUD, filters, status, position, history)."""

from __future__ import annotations

import uuid

import pytest


def task_payload(project_id: str, **overrides):
    return {
        "projectId": project_id,
        "title": f"Tarefa API {uuid.uuid4().hex[:8]}",
        "description": "Tarefa usada para validar a API.",
        "status": "Backlog",
        "priority": "Medium",
        "assigneeId": None,
        "dueDate": None,
        "estimatedHours": 4,
    } | overrides


@pytest.mark.trace("CT03", "RF05", "RF06")
def test_create_task_without_due_date_and_assignee(api, workspace):
    project = workspace.project()

    response = api.post("/api/tasks", task_payload(project["id"]))

    assert response.status_code == 201
    task = response.json()
    workspace.tasks.append(task["id"])
    assert task["status"] == "Backlog"
    assert task["dueDate"] is None and task["assigneeId"] is None
    assert task["projectName"] == project["name"]
    assert api.get(f"/api/tasks/{task['id']}").json()["id"] == task["id"]


@pytest.mark.negative
@pytest.mark.trace("CT04", "RF05", "RF09")
def test_create_task_for_unknown_project_is_rejected(api):
    response = api.post("/api/tasks", task_payload(str(uuid.uuid4())))

    assert response.status_code == 404
    assert response.json()["detail"] == "Projeto não encontrado."


@pytest.mark.trace("CT15", "CT16", "CT17", "CT18", "CT19", "CT20", "RF05")
@pytest.mark.parametrize(
    ("hours", "expected"),
    [
        pytest.param(0, 400, marks=pytest.mark.negative),
        (1, 201),
        (2, 201),
        (199, 201),
        (200, 201),
        pytest.param(201, 400, marks=pytest.mark.negative),
    ],
    ids=lambda value: f"{value}h",
)
def test_task_estimated_hours_boundaries(api, workspace, hours, expected):
    project = workspace.project()

    response = api.post("/api/tasks", task_payload(project["id"], estimatedHours=hours))

    assert response.status_code == expected, response.text
    if expected == 201:
        workspace.tasks.append(response.json()["id"])
        assert response.json()["estimatedHours"] == hours
    else:
        assert "EstimatedHours" in response.json()["errors"]


@pytest.mark.trace("CT05", "RF07")
def test_filters_return_the_intersection(api, workspace):
    member = workspace.member()
    project = workspace.project(owner_id=member["id"])
    target = workspace.task(project["id"], status="Review", priority="Critical", assigneeId=member["id"])
    workspace.task(project["id"], status="Backlog", priority="Critical", assigneeId=member["id"])
    workspace.task(project["id"], status="Review", priority="Low", assigneeId=member["id"])

    response = api.get("/api/tasks", params={
        "projectId": project["id"], "status": "Review", "priority": "Critical", "assigneeId": member["id"],
    })

    assert response.status_code == 200
    assert [item["id"] for item in response.json()] == [target["id"]]


@pytest.mark.trace("CT06", "RF07")
def test_filters_without_match_return_empty_list(api, workspace):
    project = workspace.project()
    workspace.task(project["id"], priority="Low")

    response = api.get("/api/tasks", params={"projectId": project["id"], "priority": "Critical"})

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.trace("NEW-05", "RF07")
def test_search_filter_is_case_insensitive(api, workspace):
    project = workspace.project()
    token = uuid.uuid4().hex[:10]
    task = workspace.task(project["id"], title=f"Busca {token}")

    response = api.get("/api/tasks", params={"search": token.upper()})

    assert [item["id"] for item in response.json()] == [task["id"]]


@pytest.mark.trace("NEW-06", "RF05")
def test_update_task_changes_fields(api, workspace):
    project = workspace.project()
    task = workspace.task(project["id"])

    response = api.put(f"/api/tasks/{task['id']}", task_payload(
        project["id"], title="Titulo atualizado", priority="High", status="InProgress", estimatedHours=9))

    assert response.status_code == 200
    updated = response.json()
    assert (updated["title"], updated["priority"], updated["status"], updated["estimatedHours"]) == (
        "Titulo atualizado", "High", "InProgress", 9)


@pytest.mark.trace("CT29", "RF06")
def test_status_change_is_recorded_once_in_history(api, workspace):
    project = workspace.project()
    task = workspace.task(project["id"])

    changed = api.patch(f"/api/tasks/{task['id']}/status", {"status": "InProgress"})
    same = api.patch(f"/api/tasks/{task['id']}/status", {"status": "InProgress"})
    history = api.get(f"/api/tasks/{task['id']}/history")

    assert changed.status_code == 200 and changed.json()["status"] == "InProgress"
    assert same.status_code == 200
    assert history.status_code == 200
    transitions = [(entry["fromStatus"], entry["toStatus"]) for entry in history.json()]
    assert transitions == [(None, "Backlog"), ("Backlog", "InProgress")]


@pytest.mark.negative
@pytest.mark.trace("NEW-07", "RF06", "RF09")
def test_status_change_with_invalid_value_returns_400(api, workspace):
    task = workspace.task(workspace.project()["id"])

    response = api.patch(f"/api/tasks/{task['id']}/status", {"status": "Inexistente"})

    assert response.status_code == 400


@pytest.mark.trace("NEW-08", "RF06")
def test_move_task_updates_column_and_position(api, workspace):
    project = workspace.project()
    task = workspace.task(project["id"])

    response = api.patch(f"/api/tasks/{task['id']}/position", {"status": "Review", "position": 0})

    assert response.status_code == 200
    assert response.json()["status"] == "Review"
    assert response.json()["position"] == 0


@pytest.mark.negative
@pytest.mark.trace("NEW-09", "RF09")
def test_get_unknown_task_returns_404(api):
    response = api.get(f"/api/tasks/{uuid.uuid4()}")

    assert response.status_code == 404
    assert "detail" in response.json()


@pytest.mark.trace("NEW-10", "RF05")
def test_delete_task_returns_204_and_removes_resource(api, workspace):
    task = workspace.task(workspace.project()["id"])

    response = api.delete(f"/api/tasks/{task['id']}")

    assert response.status_code == 204
    assert api.get(f"/api/tasks/{task['id']}").status_code == 404
