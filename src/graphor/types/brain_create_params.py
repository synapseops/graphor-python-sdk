from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["BrainCreateParams"]


class BrainCreateParams(TypedDict, total=False):
    name: Required[str]
    """Unique in the project."""

    auto_update: bool
    """Update the Brain by itself when the sources change (default `False`).

    The updates count toward the organization's daily Brain limit.
    """

    description: Optional[str]

    guidance: Optional[str]
    """What the builder should follow, in every build of this Brain.

    It can be set only here, or in the web app.
    """

    source_folders: Optional[SequenceNotStr[str]]
    """Cover only the sources at or below these folders.

    `None` covers the whole project.
    """
