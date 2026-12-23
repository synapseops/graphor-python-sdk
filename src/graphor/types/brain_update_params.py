from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["BrainUpdateParams"]


class BrainUpdateParams(TypedDict, total=False):
    auto_update: bool

    description: Optional[str]
    """`None` clears it."""

    name: str

    source_folders: Optional[SequenceNotStr[str]]
    """Cover only the sources at or below these folders.

    `None` covers the whole project.
    """
