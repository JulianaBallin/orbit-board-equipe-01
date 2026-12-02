"""Functional tests for /api/team-members, /api/dashboard and /health."""

from __future__ import annotations

import uuid
from datetime import date, timedelta

import pytest


def member_payload(**overrides):
    token = uuid.uuid4().hex[:10]
    return {"name": "Renata Vasconcelos", "role": "Backend Developer",
            "email": f"renata.{token}@example.com"} | overrides


@pytest.mark.trace("CT07", "RF03")
def test_create_member_generates_initials(api, workspace):
    payload = member_payload(name="Renata Vasconcelos")

    response = api.post("/api/team-members", payload)

    assert response.status_code == 201
    member = response.json()
    workspace.members.append(member["id"])
    assert member["initials"] == "RV"
    assert (member["name"], member["role"], member["email"]) == (payload["name"], payload["role"], payload["email"])
    assert any(item["id"] == member["id"] for item in api.get("/api/team-members").json())


@pytest.mark.negative
@pytest.mark.trace("CT08", "RF03", "RF09")
def test_create_member_with_duplicate_email_ignoring_case_returns_409(api, workspace):
    existing = workspace.member()

    response = api.post("/api/team-members", member_payload(email=existing["email"].upper()))

    assert response.status_code == 409
    assert response.json()["detail"] == "Já existe um integrante com esse email."


@pytest.mark.negative
@pytest.mark.trace("NEW-11", "RF03", "RF09")
@pytest.mark.parametrize("field,value", [("email", "sem-arroba"), ("name", "ab"), ("role", "x")])
def test_create_member_with_invalid_field_returns_400(api, field, value):
    response = api.post("/api/team-members", member_payload(**{field: value}))

    assert response.status_code == 400
    assert field.capitalize() in response.json()["errors"]


@pytest.mark.trace("NEW-12", "RF03")
def test_update_member_keeps_own_email_and_recalculates_initials(api, workspace):
    member = workspace.member()

    response = api.put(f"/api/team-members/{member['id']}", {
        "name": "Zeca Pagodinho Neto", "role": "Tech Lead", "email": member["email"]})

    assert response.status_code == 200
    assert (response.json()["initials"], response.json()["role"]) == ("ZN", "Tech Lead")


@pytest.mark.negative
@pytest.mark.trace("CT25", "CT26", "CT27", "RF04")
def test_delete_member_with_links_returns_409_with_counts(api, workspace):
    member = workspace.member()
    project = workspace.project(owner_id=member["id"])
    workspace.task(project["id"], assigneeId=member["id"])

    response = api.delete(f"/api/team-members/{member['id']}")

    assert response.status_code == 409
    assert "1 projeto" in response.json()["detail"] and "1 tarefa" in response.json()["detail"]


@pytest.mark.trace("CT28", "RF04")
def test_delete_member_without_links_returns_204(api, workspace):
    member = workspace.member()

    response = api.delete(f"/api/team-members/{member['id']}")

    assert response.status_code == 204
    assert all(item["id"] != member["id"] for item in api.get("/api/team-members").json())


@pytest.mark.negative
@pytest.mark.trace("NEW-13", "RF04", "RF09")
def test_delete_unknown_member_returns_404(api):
    assert api.delete(f"/api/team-members/{uuid.uuid4()}").status_code == 404


@pytest.mark.trace("NEW-14", "RF09")
def test_health_check_reports_healthy(api):
    response = api.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["service"] == "OrbitBoard.Api"


@pytest.mark.trace("CT30", "RF08")
def test_dashboard_counts_new_overdue_task(api, workspace):
    before = api.get("/api/dashboard").json()
    # The task due date cannot precede the project start, so the project starts 10 days ago.
    project = workspace.project(startDate=(date.today() - timedelta(days=10)).isoformat())
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    workspace.task(project["id"], dueDate=yesterday, status="InProgress")
    after = api.get("/api/dashboard").json()

    assert after["totalTasks"] == before["totalTasks"] + 1
    assert after["overdueTasks"] == before["overdueTasks"] + 1
    assert after["totalProjects"] == before["totalProjects"] + 1
    assert set(after["tasksByStatus"]) == {"Backlog", "InProgress", "Review", "Done"}
