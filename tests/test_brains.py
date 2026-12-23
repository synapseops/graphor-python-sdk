"""Brains: what each method sends and returns, what is never retried, and the
checks of `ask` with a Brain, against a fake API."""

from __future__ import annotations

import json
from typing import Any, Dict, List, Union, Callable, Optional, cast

import httpx
import pytest

from graphor import (
    Graphor,
    AsyncGraphor,
    GraphorError,
    ConflictError,
    NotFoundError,
    APIStatusError,
    RateLimitError,
    InternalServerError,
    BrainNotAppliedError,
    APIResponseValidationError,
    FolderScopeNotAppliedError,
)
from graphor.types import (
    BrainDetail,
    BrainFileChange,
    BrainEditResponse,
    BrainListResponse,
    BrainReadResponse,
    SourceAskResponse,
    BrainFilesResponse,
    BrainCreateResponse,
    BrainRestoreResponse,
    BrainVersionsResponse,
)

BASE_URL = "https://api.example.test/v1"
ID = "11111111-1111-4111-8111-111111111111"
V1 = "22222222-2222-4222-8222-222222222222"
V2 = "33333333-3333-4333-8333-333333333333"

DETAIL: Dict[str, Any] = {
    "id": ID,
    "name": "Main",
    "description": None,
    "ask_available": True,
    "build": {"status": "running", "id": "b1", "error": None, "mode": "update", "origin": "api", "phase": "writing"},
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-01-02T00:00:00Z",
    "file_count": 3,
    "version_id": V1,
    "previous_version_id": None,
    "auto_update": False,
    "guidance": None,
    "source_folders": ["Contracts"],
}
FILE: Dict[str, Any] = {
    "content": "# Index",
    "path": "index.md",
    "sha256": "a" * 64,
    "start_line": 1,
    "total_lines": 1,
    "version_id": V1,
    "next_start_char": None,
    "next_start_line": None,
}
FILES: Dict[str, Any] = {
    "entries": [{"path": "topics", "type": "folder"}, {"path": "index.md", "type": "file", "size": 7}],
    "total": 2,
    "version_id": V1,
    "next_offset": None,
}
VERSIONS: Dict[str, Any] = {
    "versions": [{"id": V1, "created_at": "2026-01-01", "current": True, "file_count": 3, "kind": "edit"}]
}
EDITED: Dict[str, Any] = {"created": True, "files": {"a.md": "b" * 64, "b.md": None}, "version_id": V2}
PUT: BrainFileChange = {"op": "put", "path": "a.md", "content": "x"}
CHANGES: List[BrainFileChange] = [
    PUT,
    {"op": "put", "path": "b.md", "content": "y", "expected_sha256": None},
    {"op": "delete", "path": "c.md", "expected_sha256": "c" * 64},
    {"op": "move", "path": "d.md", "new_path": "e.md", "expected_sha256": "d" * 64},
]

AnyClient = Union[Graphor, AsyncGraphor]


class FakeAPI:
    """Records each request and gives every one the same answer."""

    def __init__(self) -> None:
        self.requests: List[httpx.Request] = []
        self.reply: Callable[[httpx.Request], httpx.Response] = lambda _r: httpx.Response(200, json={})

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        return self.reply(request)

    def answer(self, status: int, body: Any, headers: Optional[Dict[str, str]] = None) -> None:
        self.reply = lambda _r: httpx.Response(status, json=body, headers=headers)

    def last_json(self) -> Any:
        content = self.requests[-1].content
        return json.loads(content) if content else None

    def last_query(self) -> Dict[str, str]:
        return dict(self.requests[-1].url.params.multi_items())


@pytest.fixture
def api() -> FakeAPI:
    return FakeAPI()


@pytest.fixture(params=["sync", "async"])
def make(request: pytest.FixtureRequest, api: FakeAPI) -> Callable[..., AnyClient]:
    """Makes a client of each kind on the fake API; `_call` runs its methods."""

    def build(**kwargs: Any) -> AnyClient:
        transport = httpx.MockTransport(api.handler)
        if request.param == "sync":
            return Graphor(
                api_key="test-key", base_url=BASE_URL, http_client=httpx.Client(transport=transport), **kwargs
            )
        return AsyncGraphor(
            api_key="test-key", base_url=BASE_URL, http_client=httpx.AsyncClient(transport=transport), **kwargs
        )

    return build


Make = Callable[..., AnyClient]


async def _call(resource: Any, method: str, *args: Any, **kwargs: Any) -> Any:
    """The result of a method of either client."""
    result = getattr(resource, method)(*args, **kwargs)
    return await result if hasattr(result, "__await__") else result


async def _parse(response: Any, **kwargs: Any) -> Any:
    parsed = response.parse(**kwargs)
    return await parsed if hasattr(parsed, "__await__") else parsed


async def _parse_streamed(resource: Any, method: str, *args: Any, **kwargs: Any) -> Any:
    manager = getattr(resource.with_streaming_response, method)(*args, **kwargs)
    if hasattr(manager, "__aenter__"):
        async with manager as response:
            return await response.parse()
    with manager as response:
        return response.parse()


# --- every method --------------------------------------------------------------

# name, positional arguments, keyword arguments, verb, path, body sent, answer, type
METHODS: List[Any] = [
    ("list", (), {}, "GET", "/brains", None, {"brains": [DETAIL]}, BrainListResponse),
    ("retrieve", (ID,), {}, "GET", f"/brains/{ID}", None, DETAIL, BrainDetail),
    (
        "create",
        (),
        {"name": "Main"},
        "POST",
        "/brains",
        {"name": "Main"},
        {**DETAIL, "warnings": ["guidance_flagged"]},
        BrainCreateResponse,
    ),
    ("update", (ID,), {"auto_update": True}, "PATCH", f"/brains/{ID}", {"auto_update": True}, DETAIL, BrainDetail),
    ("delete", (ID,), {}, "DELETE", f"/brains/{ID}", None, None, None),
    ("build", (ID,), {"mode": "update"}, "POST", f"/brains/{ID}/build", {"mode": "update"}, DETAIL, BrainDetail),
    ("cancel_build", (ID,), {}, "POST", f"/brains/{ID}/build/cancel", None, DETAIL, BrainDetail),
    ("files", (ID,), {}, "GET", f"/brains/{ID}/files", None, FILES, BrainFilesResponse),
    ("read", (ID,), {"path": "index.md"}, "GET", f"/brains/{ID}/file", None, FILE, BrainReadResponse),
    ("versions", (ID,), {}, "GET", f"/brains/{ID}/versions", None, VERSIONS, BrainVersionsResponse),
    (
        "edit",
        (ID,),
        {"changes": CHANGES},
        "POST",
        f"/brains/{ID}/versions",
        {"changes": CHANGES},
        EDITED,
        BrainEditResponse,
    ),
    (
        "restore",
        (V1,),
        {"brain_id": ID, "expected_version_id": V2},
        "POST",
        f"/brains/{ID}/versions/{V1}/restore",
        {"expected_version_id": V2},
        {"version_id": V2, "auto_update": None, "flagged_files": []},
        BrainRestoreResponse,
    ),
]
NAMES = [method[0] for method in METHODS]
READS = {"list", "retrieve", "files", "read", "versions"}


@pytest.mark.parametrize("strict", [False, True])
@pytest.mark.parametrize(("name", "args", "kwargs", "verb", "path", "body", "answer", "model"), METHODS, ids=NAMES)
async def test_what_is_sent_and_returned(
    api: FakeAPI,
    make: Make,
    name: str,
    args: Any,
    kwargs: Dict[str, Any],
    verb: str,
    path: str,
    body: Any,
    answer: Any,
    model: Any,
    strict: bool,
) -> None:
    if model is None:
        api.reply = lambda _r: httpx.Response(204)
    else:
        api.answer(200, answer)
    brains = make(_strict_response_validation=strict).brains

    result = await _call(brains, name, *args, **kwargs)
    assert len(api.requests) == 1
    assert (api.requests[0].method, api.requests[0].url.path) == (verb, "/v1" + path)
    assert api.last_json() == body
    assert api.last_query() == ({"path": "index.md"} if name == "read" else {})

    raw = await _parse(await _call(brains.with_raw_response, name, *args, **kwargs))
    streamed = await _parse_streamed(brains, name, *args, **kwargs)
    for each in (result, raw, streamed):
        if model is None:
            assert each is None
        else:
            assert type(each) is model
            assert each.to_dict() == answer


async def test_the_state_of_a_build_is_read(api: FakeAPI, make: Make) -> None:
    api.answer(200, DETAIL)
    brain = await _call(make().brains, "retrieve", ID)
    assert (brain.build.status, brain.build.origin, brain.build.phase) == ("running", "api", "writing")
    assert brain.source_folders == ["Contracts"]


async def test_the_queries_of_files_and_read(api: FakeAPI, make: Make) -> None:
    brains = make().brains
    await _call(brains, "files", ID, path="topics", depth=1, offset=0, limit=10, version_id=V1)
    assert api.last_query() == {"path": "topics", "depth": "1", "offset": "0", "limit": "10", "version_id": V1}
    await _call(
        brains, "read", ID, path="a b/ç&d.md", start_line=3, start_char=7, max_lines=5, max_chars=1000, version_id=V1
    )
    assert api.last_query() == {
        "path": "a b/ç&d.md",
        "start_line": "3",
        "start_char": "7",
        "max_lines": "5",
        "max_chars": "1000",
        "version_id": V1,
    }
    # The next page of a file, as its answer gives it.
    await _call(brains, "read", ID, path="index.md", start_line=3, start_char=None)
    assert api.last_query() == {"path": "index.md", "start_line": "3"}


# --- left out or null ------------------------------------------------------------


async def test_an_explicit_none_is_sent_as_null(api: FakeAPI, make: Make) -> None:
    brains = make().brains
    await _call(brains, "update", ID, description=None, source_folders=None)
    assert api.last_json() == {"description": None, "source_folders": None}
    await _call(brains, "update", ID, description=None)
    assert api.last_json() == {"description": None}
    await _call(brains, "create", name="Main", description=None, guidance=None, source_folders=None)
    assert api.last_json() == {"name": "Main", "description": None, "guidance": None, "source_folders": None}


async def test_a_field_left_out_is_not_sent(api: FakeAPI, make: Make) -> None:
    brains = make().brains
    await _call(brains, "update", ID, name="New")
    assert api.last_json() == {"name": "New"}
    await _call(brains, "update", ID, auto_update=False, source_folders=("A", "B"))
    assert api.last_json() == {"auto_update": False, "source_folders": ["A", "B"]}
    await _call(brains, "edit", ID, changes=(change for change in [PUT]))
    assert api.last_json() == {"changes": [PUT]}


# --- ids -------------------------------------------------------------------------


async def test_an_id_cannot_leave_its_place_in_the_path(api: FakeAPI, make: Make) -> None:
    brains = make().brains
    await _call(brains, "retrieve", "a/../../sources")
    assert api.requests[-1].url.raw_path == b"/v1/brains/a%2F..%2F..%2Fsources"
    await _call(brains, "restore", "v?x#y", brain_id="a/b", expected_version_id=V2)
    assert api.requests[-1].url.raw_path == b"/v1/brains/a%2Fb/versions/v%3Fx%23y/restore"
    with pytest.raises(ValueError):
        await _call(brains, "retrieve", "..")
    assert len(api.requests) == 2


@pytest.mark.parametrize("value", ["", None])
@pytest.mark.parametrize("method", [m for m in METHODS if m[1]], ids=[m[0] for m in METHODS if m[1]])
async def test_an_empty_id_is_refused(api: FakeAPI, make: Make, method: Any, value: Any) -> None:
    name, _args, kwargs = method[:3]
    brains = make().brains
    with pytest.raises(ValueError, match="Expected a non-empty value for"):
        await _call(brains, name, value, **kwargs)
    if name == "restore":
        with pytest.raises(ValueError, match="`brain_id`"):
            await _call(brains, name, V1, brain_id=value, expected_version_id=V2)
    assert api.requests == []


@pytest.mark.parametrize(("name", "kwargs"), [("files", {}), ("read", {"path": "index.md"})])
async def test_an_empty_version_id_never_reads_the_current_version(
    api: FakeAPI, make: Make, name: str, kwargs: Dict[str, Any]
) -> None:
    with pytest.raises(ValueError, match="`version_id`"):
        await _call(make().brains, name, ID, version_id="", **kwargs)
    assert api.requests == []


# --- retries ---------------------------------------------------------------------

BUSY = {"detail": "busy", "code": "service.unavailable"}
RETRY = {"x-should-retry": "true", "retry-after-ms": "1"}


@pytest.mark.parametrize("method", METHODS, ids=NAMES)
async def test_only_reads_are_retried(api: FakeAPI, make: Make, method: Any) -> None:
    name, args, kwargs = method[:3]
    api.answer(503, BUSY, headers=RETRY)
    expected = 3 if name in READS else 1
    for client in (make(max_retries=2), make().with_options(max_retries=2)):
        for resource in (client.brains, client.brains.with_raw_response):
            api.requests.clear()
            with pytest.raises(InternalServerError):
                await _call(resource, name, *args, **kwargs)
            assert len(api.requests) == expected


@pytest.mark.parametrize("method", [m for m in METHODS if m[0] not in READS], ids=[n for n in NAMES if n not in READS])
async def test_a_write_is_not_retried_after_a_timeout(api: FakeAPI, make: Make, method: Any) -> None:
    def timeout(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("timed out", request=request)

    api.reply = timeout
    name, args, kwargs = method[:3]
    with pytest.raises(GraphorError):
        await _call(make(max_retries=3).brains, name, *args, **kwargs)
    assert len(api.requests) == 1


# --- errors ----------------------------------------------------------------------


async def test_a_refused_edit_carries_its_facts(api: FakeAPI, make: Make) -> None:
    conflicts = [{"path": "a.md", "reason": "changed", "existing_path": None, "sha256": "f" * 64}]
    body = {"detail": "It changed.", "code": "brain.version_conflict", "conflicts": conflicts}
    api.answer(409, body)
    with pytest.raises(ConflictError) as info:
        await _call(make().brains, "edit", ID, changes=[PUT])
    assert info.value.body == body


async def test_an_api_without_brains_answers_not_found(api: FakeAPI, make: Make) -> None:
    api.answer(404, {"detail": "Not Found"})
    with pytest.raises(NotFoundError):
        await _call(make().brains, "list")


# --- ask with a Brain --------------------------------------------------------------

QUESTION = "What does the contract say?"
ANSWER: Dict[str, Any] = {"answer": "Fine.", "conversation_id": "conv-1", "brain_id": ID, "brain_version_id": V1}


def _late(status_code: int, code: str, **extra: Any) -> Dict[str, Any]:
    return {"detail": "No.", "code": code, "status_code": status_code, "retryable": False, **extra}


def _ask_each_way(client: AnyClient, **kwargs: Any) -> List[Callable[[], Any]]:
    """The question asked directly, and through the raw and the streaming responses."""

    async def raw() -> Any:
        return await _parse(await _call(client.sources.with_raw_response, "ask", question=QUESTION, **kwargs))

    return [
        lambda: _call(client.sources, "ask", question=QUESTION, **kwargs),
        raw,
        lambda: _parse_streamed(client.sources, "ask", question=QUESTION, **kwargs),
    ]


strictness = pytest.mark.parametrize("strict", [False, True], ids=["loose", "strict"])


@strictness
async def test_ask_sends_the_id_and_returns_the_answer(api: FakeAPI, make: Make, strict: bool) -> None:
    api.answer(200, ANSWER)
    for ask in _ask_each_way(make(_strict_response_validation=strict), brain_id=ID):
        got = await ask()
        assert api.last_json() == {"question": QUESTION, "brain_id": ID}
        assert type(got) is SourceAskResponse
        assert (got.answer, got.brain_id, got.brain_version_id) == ("Fine.", ID, V1)


@pytest.mark.parametrize(
    "brain_id",
    [
        "ABCDEF11-1111-4111-8111-111111111111",
        "abcdef11111141118111111111111111",
        "{abcdef11-1111-4111-8111-111111111111}",
        "urn:uuid:abcdef11-1111-4111-8111-111111111111",
    ],
)
async def test_another_form_of_the_id_is_the_same_id(api: FakeAPI, make: Make, brain_id: str) -> None:
    api.answer(200, {**ANSWER, "brain_id": "abcdef11-1111-4111-8111-111111111111"})
    got = await _call(make().sources, "ask", question=QUESTION, brain_id=brain_id)
    assert got.answer == "Fine."
    assert api.last_json()["brain_id"] == brain_id  # sent as given
    api.answer(200, ANSWER)
    with pytest.raises(BrainNotAppliedError):
        await _call(make().sources, "ask", question=QUESTION, brain_id=brain_id)


@strictness
async def test_a_late_failure_raises_its_own_error(api: FakeAPI, make: Make, strict: bool) -> None:
    client = make(_strict_response_validation=strict, max_retries=2)
    for ask in _ask_each_way(client, brain_id=ID):
        api.requests.clear()
        late = _late(429, "brain.turns_busy", retry_after=30)
        api.reply = lambda _r, late=late: httpx.Response(200, content=b"  \n " + json.dumps(late).encode())
        with pytest.raises(RateLimitError) as info:
            await ask()
        assert info.value.response.headers["retry-after"] == "30"
        assert cast(Dict[str, Any], info.value.body)["code"] == "brain.turns_busy"
        api.answer(200, _late(503, "chat.brain_load_failed"))
        with pytest.raises(InternalServerError):
            await ask()
        assert len(api.requests) == 2


@strictness
@pytest.mark.parametrize("echo", ["missing", None, V2])
async def test_an_answer_without_the_brain_is_refused(api: FakeAPI, make: Make, echo: Any, strict: bool) -> None:
    answer = {**ANSWER, "brain_id": echo}
    if echo == "missing":
        del answer["brain_id"]
    api.answer(200, answer)
    for ask in _ask_each_way(make(_strict_response_validation=strict, max_retries=2), brain_id=ID):
        api.requests.clear()
        with pytest.raises(BrainNotAppliedError) as info:
            await ask()
        assert (info.value.brain_id, info.value.conversation_id) == (ID, "conv-1")
        assert len(api.requests) == 1


async def test_an_answer_that_is_not_json_is_refused(api: FakeAPI, make: Make) -> None:
    api.reply = lambda _r: httpx.Response(200, text="<html>hello</html>", headers={"content-type": "text/html"})
    with pytest.raises(BrainNotAppliedError) as info:
        await _call(make().sources, "ask", question=QUESTION, brain_id=ID)
    assert info.value.conversation_id is None


async def test_strict_mode_still_validates_an_answer_with_a_brain(api: FakeAPI, make: Make) -> None:
    api.answer(200, {"brain_id": ID})  # no `answer`
    with pytest.raises(APIResponseValidationError):
        await _call(make(_strict_response_validation=True).sources, "ask", question=QUESTION, brain_id=ID)


@pytest.mark.parametrize("brain_id", ["", "  ", 7, [ID], False])
async def test_a_value_that_is_not_an_id_is_refused_before_any_request(api: FakeAPI, make: Make, brain_id: Any) -> None:
    client = make()
    for resource in (client.sources, client.sources.with_raw_response):
        with pytest.raises(GraphorError, match="must be the id of a Brain"):
            await _call(resource, "ask", question=QUESTION, brain_id=brain_id)
    assert api.requests == []


async def test_without_a_brain_nothing_is_checked(api: FakeAPI, make: Make) -> None:
    api.answer(200, {"answer": "Plain."})
    sources = make().sources
    got = await _call(sources, "ask", question=QUESTION)
    assert (got.answer, got.brain_id) == ("Plain.", None)
    assert api.last_json() == {"question": QUESTION}
    assert (await _call(sources, "ask", question=QUESTION, brain_id=None)).answer == "Plain."
    # A late failure without a Brain and without folders is returned as before.
    api.answer(200, {"answer": "", **_late(503, "service.unavailable")})
    assert (await _call(sources, "ask", question=QUESTION)).answer == ""


async def test_folders_and_a_brain_are_both_checked(api: FakeAPI, make: Make) -> None:
    sources = make().sources
    api.answer(200, ANSWER)
    with pytest.raises(FolderScopeNotAppliedError):
        await _call(sources, "ask", question=QUESTION, brain_id=ID, folders=["A"])
    api.answer(200, {"answer": "Fine.", "folders": ["A"]})
    with pytest.raises(BrainNotAppliedError):
        await _call(sources, "ask", question=QUESTION, brain_id=ID, folders=["A"])
    api.answer(200, {**ANSWER, "folders": ["A"]})
    assert (await _call(sources, "ask", question=QUESTION, brain_id=ID, folders=["A"])).answer == "Fine."


async def test_parse_to_another_type(api: FakeAPI, make: Make) -> None:
    raw_sources = make().sources.with_raw_response
    api.answer(200, ANSWER)
    raw = await _call(raw_sources, "ask", question=QUESTION, brain_id=ID)
    assert await _parse(raw, to=Dict[str, Any]) == ANSWER
    assert json.loads(await _parse(raw, to=str)) == ANSWER
    api.answer(200, {"answer": "Fine."})
    raw = await _call(raw_sources, "ask", question=QUESTION, brain_id=ID)
    for to in (Dict[str, Any], str):
        with pytest.raises(BrainNotAppliedError):
            await _parse(raw, to=to)
    # The raw response is what was asked for: it is not checked.
    assert isinstance(await _parse(raw, to=httpx.Response), httpx.Response)
    assert json.loads(await _parse(raw, to=bytes)) == {"answer": "Fine."}


def test_brain_not_applied_is_not_a_status_error() -> None:
    assert issubclass(BrainNotAppliedError, GraphorError)
    assert not issubclass(BrainNotAppliedError, APIStatusError)
