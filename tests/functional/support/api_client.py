"""Thin HTTP client and data factories for the OrbitBoard API."""

from __future__ import annotations

import os
import uuid
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Any

import requests

API_URL = os.getenv("ORBITBOARD_API_URL", "http://localhost:5200").rstrip("/")
UI_URL = os.getenv("ORBITBOARD_UI_URL", "http://localhost:5173").rstrip("/")
REQUEST_TIMEOUT = 10


def unique(prefix: str) -> str:
    """Return a readable, collision-free label for test data."""
    return f"{prefix} {uuid.uuid4().hex[:8]}"


class OrbitBoardApi:
    """Wrapper around ``requests`` that keeps base URL and timeout in one place."""

    def __init__(self, base_url: str = API_URL) -> None:
        self.base_url = base_url
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        kwargs.setdefault("timeout", REQUEST_TIMEOUT)
        return self.session.request(method, f"{self.base_url}{path}", **kwargs)

    def get(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, payload: dict[str, Any]) -> requests.Response:
        return self.request("POST", path, json=payload)

    def put(self, path: str, payload: dict[str, Any]) -> requests.Response:
        return self.request("PUT", path, json=payload)

    def patch(self, path: str, payload: dict[str, Any]) -> requests.Response:
        return self.request("PATCH", path, json=payload)

    def delete(self, path: str) -> requests.Response:
        return self.request("DELETE", path)


@dataclass
class Workspace:
    """Creates isolated data and removes it at the end of each test."""

    api: OrbitBoardApi
    members: list[str] = field(default_factory=list)
    projects: list[str] = field(default_factory=list)
    tasks: list[str] = field(default_factory=list)

    def member(self, **overrides: Any) -> dict[str, Any]:
        token = uuid.uuid4().hex[:10]
        payload = {
            "name": f"Tester {token}",
            "role": "Quality Analyst",
            "email": f"tester.{token}@example.com",
        } | overrides
        response = self.api.post("/api/team-members", payload)
        assert response.status_code == 201, response.text
        body = response.json()
        self.members.append(body["id"])
        return body

    def project(self, owner_id: str | None = None, **overrides: Any) -> dict[str, Any]:
        owner_id = owner_id or self.member()["id"]
        today = date.today()
        payload = {
            "name": unique("Projeto QA"),
            "description": "Projeto criado pela suite automatizada de testes.",
            "status": "Active",
            "startDate": today.isoformat(),
            "dueDate": (today + timedelta(days=30)).isoformat(),
            "ownerId": owner_id,
        } | overrides
        response = self.api.post("/api/projects", payload)
        assert response.status_code == 201, response.text
        body = response.json()
        self.projects.append(body["id"])
        return body

    def task(self, project_id: str, **overrides: Any) -> dict[str, Any]:
        payload = {
            "projectId": project_id,
            "title": unique("Tarefa QA"),
            "description": "Tarefa criada pela suite automatizada.",
            "status": "Backlog",
            "priority": "Medium",
            "assigneeId": None,
            "dueDate": None,
            "estimatedHours": 4,
        } | overrides
        response = self.api.post("/api/tasks", payload)
        assert response.status_code == 201, response.text
        body = response.json()
        self.tasks.append(body["id"])
        return body

    def cleanup(self) -> None:
        """Delete in dependency order. Failures are ignored on purpose (best effort)."""
        for task_id in self.tasks:
            self.api.delete(f"/api/tasks/{task_id}")
        for project_id in self.projects:
            # Pending tasks were removed above; done tasks are removed in cascade.
            self.api.delete(f"/api/projects/{project_id}")
        for member_id in self.members:
            self.api.delete(f"/api/team-members/{member_id}")
