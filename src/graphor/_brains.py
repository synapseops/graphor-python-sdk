"""A question that names a Brain fails closed.

The API echoes the Brain it used as `brain_id`. An answer without it comes from
an API that ignored the parameter, so it was not drawn from the Brain: `ask`
raises `BrainNotAppliedError` instead of returning it.
"""

from __future__ import annotations

import re
import json
from typing import Any, List, Union, Callable

import httpx

from ._types import NotGiven, not_given
from ._folders import _field, _given, _envelope, scope_check, streamed_error, scope_sends_folders
from ._exceptions import GraphorError, BrainNotAppliedError

__all__ = ["check_brain_id_arg", "ask_sends_scope", "ask_check"]

_Check = Callable[[Any], Any]


def _canonical(brain_id: str) -> str:
    """An id without its case, hyphens and wrappers: the API accepts it in any of these forms."""
    return re.sub(r"[{}-]", "", re.sub(r"^urn:uuid:", "", brain_id.strip().lower()))


def check_brain_id_arg(brain_id: object) -> None:
    """Refuse a `brain_id` that is not an id before any request."""
    if _given(brain_id) and not (isinstance(brain_id, str) and brain_id.strip()):
        raise GraphorError("`brain_id` must be the id of a Brain, as `brains.list()` returns it.")


def ask_sends_scope(folders: object, brain_id: object) -> bool:
    """Whether the answer of `ask` has something to echo: `folders` or `brain_id`."""
    return scope_sends_folders(folders) or isinstance(brain_id, str)


def ask_check(client: Any, method: str, path: str, *, folders: object, brain_id: object) -> Union[_Check, NotGiven]:
    """The `post_parser` of `ask`: the checks of `folders` and of `brain_id`, for those that were sent."""
    checks: List[_Check] = []
    if scope_sends_folders(folders):
        checks.append(scope_check(client, method, path))
    if isinstance(brain_id, str):
        checks.append(brain_check(client, method, path, brain_id))
    if not checks:
        return not_given

    def check(parsed: Any) -> Any:
        for each in checks:
            parsed = each(parsed)
        return parsed

    return check


def brain_check(client: Any, method: str, path: str, brain_id: str) -> _Check:
    """A failure streamed as a 200 raises its status error; an answer without the
    same `brain_id` raises `BrainNotAppliedError`."""

    def check(parsed: Any) -> Any:
        if isinstance(parsed, (httpx.Response, bytes)):
            return parsed  # asked for with `parse(to=...)`: raw, so not checked
        data: Any = _decoded(parsed) if isinstance(parsed, str) else parsed
        envelope = _envelope(data)
        if envelope is not None:
            raise streamed_error(client, method, path, envelope)
        echo = _field(data, "brain_id")
        if not isinstance(echo, str) or _canonical(echo) != _canonical(brain_id):
            conversation_id = _field(data, "conversation_id")
            raise BrainNotAppliedError(
                "The API did not use the Brain of `brain_id`: the answer does not carry it. "
                "The SDK refused the result, which was not drawn from that Brain.",
                brain_id=brain_id,
                conversation_id=conversation_id if isinstance(conversation_id, str) else None,
            )
        return parsed

    return check


def _decoded(text: str) -> object:
    """The JSON of a text result: `parse(to=str)`, or a body that is not JSON at all,
    which the SDK returns as text and which carries no `brain_id`."""
    try:
        return json.loads(text)
    except ValueError:
        return None
