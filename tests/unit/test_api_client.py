"""Unit tests for the API client and data factory, isolating HTTP with mocks."""

from unittest.mock import MagicMock, call, patch

import pytest

from support.api_client import OrbitBoardApi, Workspace, unique


def response(status, body=None):
    mocked = MagicMock()
    mocked.status_code = status
    mocked.json.return_value = body or {}
    mocked.text = str(body)
    return mocked


def test_unique_labels_keep_prefix_and_differ():
    first, second = unique("Projeto"), unique("Projeto")

    assert first.startswith("Projeto ") and second.startswith("Projeto ")
    assert first != second


def test_request_applies_default_timeout_and_base_url():
    api = OrbitBoardApi("http://api.test")
    with patch.object(api.session, "request", return_value=response(200)) as mocked:
        api.get("/health")

    mocked.assert_called_once_with("GET", "http://api.test/health", timeout=10)


def test_request_keeps_explicit_timeout():
    api = OrbitBoardApi("http://api.test")
    with patch.object(api.session, "request", return_value=response(200)) as mocked:
        api.request("GET", "/health", timeout=1)

    assert mocked.call_args.kwargs["timeout"] == 1


@pytest.mark.parametrize(
    ("method", "verb"), [("post", "POST"), ("put", "PUT"), ("patch", "PATCH")]
)
def test_write_methods_send_json_payload(method, verb):
    api = OrbitBoardApi("http://api.test")
    with patch.object(api.session, "request", return_value=response(200)) as mocked:
        getattr(api, method)("/x", {"a": 1})

    assert mocked.call_args == call(verb, "http://api.test/x", json={"a": 1}, timeout=10)


def test_delete_uses_delete_verb():
    api = OrbitBoardApi("http://api.test")
    with patch.object(api.session, "request", return_value=response(204)) as mocked:
        api.delete("/x/1")

    assert mocked.call_args.args == ("DELETE", "http://api.test/x/1")


def test_workspace_member_registers_created_id():
    api = MagicMock()
    api.post.return_value = response(201, {"id": "m1"})
    workspace = Workspace(api)

    member = workspace.member(role="Tech Lead")

    assert member["id"] == "m1"
    assert workspace.members == ["m1"]
    assert api.post.call_args.args[1]["role"] == "Tech Lead"


def test_workspace_raises_when_api_rejects_creation():
    api = MagicMock()
    api.post.return_value = response(409, {"detail": "duplicado"})

    with pytest.raises(AssertionError):
        Workspace(api).member()


def test_workspace_project_creates_owner_when_missing():
    api = MagicMock()
    api.post.side_effect = [response(201, {"id": "m1"}), response(201, {"id": "p1"})]
    workspace = Workspace(api)

    project = workspace.project()

    assert project["id"] == "p1"
    assert api.post.call_args.args[1]["ownerId"] == "m1"


def test_cleanup_deletes_tasks_then_projects_then_members():
    api = MagicMock()
    workspace = Workspace(api, members=["m1"], projects=["p1"], tasks=["t1"])

    workspace.cleanup()

    assert api.delete.call_args_list == [
        call("/api/tasks/t1"), call("/api/projects/p1"), call("/api/team-members/m1")]


def test_workspace_task_uses_project_and_registers_id():
    api = MagicMock()
    api.post.return_value = response(201, {"id": "t1"})
    workspace = Workspace(api)

    task = workspace.task("p1", estimatedHours=9)

    assert task["id"] == "t1"
    assert workspace.tasks == ["t1"]
    payload = api.post.call_args.args[1]
    assert (payload["projectId"], payload["estimatedHours"], payload["status"]) == ("p1", 9, "Backlog")
