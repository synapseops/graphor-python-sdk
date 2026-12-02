# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["SourceDeleteParams"]


class SourceDeleteParams(TypedDict, total=False):
    file_id: Optional[str]
    """Unique identifier for the source (preferred)"""

    file_name: Optional[str]
    """The name of the file to delete (deprecated, use file_id)"""

    wait: bool
    """
    Wait for the source to be gone (up to about two minutes) before answering. When
    the delete ends in time the answer is 200 with status 'success'. When it has not
    finished by then, or with wait=false, the answer may be 202 with status
    'deleting' while the delete goes on in the background (list the sources to
    follow it).
    """
