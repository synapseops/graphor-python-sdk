"""Deleting a source: what `delete` sends and how a delete still in progress reads,
against a fake API."""

from __future__ import annotations

import json
from typing import Any, Dict, List

import httpx
import pytest

from graphor import Graphor, AsyncGraphor

BASE_URL = "https://api.example.test/v1"

DELETED: Dict[str, Any] = {
    "status": "success",
    "message": "Source deleted successfully",
    "file_id": "f1",
    "file_name": "a.pdf",
    "project_id": "p1",
    "project_name": "Project",
}
DELETING: Dict[str, Any] = {
    **DELETED,
    "status": "deleting",
    "message": "Source is being deleted; list the sources to follow it",
}


class FakeAPI:
    def __init__(self, status: int, body: Dict[str, Any]) -> None:
        self.requests: List[httpx.Request] = []
        self.status = status
        self.body = body

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        return httpx.Response(self.status, json=self.body)

    def last_json(self) -> Dict[str, Any]:
        return json.loads(self.requests[-1].content)


def _client(api: FakeAPI) -> Graphor:
    return Graphor(
        api_key="test-key",
        base_url=BASE_URL,
        http_client=httpx.Client(transport=httpx.MockTransport(api.handler)),
    )


def _async_client(api: FakeAPI) -> AsyncGraphor:
    return AsyncGraphor(
        api_key="test-key",
        base_url=BASE_URL,
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(api.handler)),
    )


def test_wait_is_not_sent_unless_given() -> None:
    api = FakeAPI(200, DELETED)
    result = _client(api).sources.delete(file_id="f1")
    assert api.requests[-1].method == "DELETE"
    assert api.requests[-1].url.path.endswith("/sources/delete")
    assert api.last_json() == {"file_id": "f1"}
    assert result.status == "success"


@pytest.mark.parametrize("wait", [True, False])
def test_wait_is_sent_when_given(wait: bool) -> None:
    api = FakeAPI(200, DELETED)
    _client(api).sources.delete(file_id="f1", wait=wait)
    assert api.last_json() == {"file_id": "f1", "wait": wait}


def test_a_202_reads_as_still_deleting() -> None:
    api = FakeAPI(202, DELETING)
    response = _client(api).sources.with_raw_response.delete(file_id="f1", wait=False)
    assert response.status_code == 202
    result = response.parse()
    assert result.status == "deleting"
    assert result.file_id == "f1"


async def test_async_sends_wait_and_reads_a_202() -> None:
    api = FakeAPI(202, DELETING)
    result = await _async_client(api).sources.delete(file_id="f1", wait=False)
    assert api.last_json() == {"file_id": "f1", "wait": False}
    assert result.status == "deleting"
