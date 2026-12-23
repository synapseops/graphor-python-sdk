from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = ["BrainFileChange", "BrainFileChangePut", "BrainFileChangeDelete", "BrainFileChangeMove"]


class BrainFileChangePut(TypedDict, total=False):
    """Create a file, or replace all of its text."""

    content: Required[str]
    """The whole file, in Markdown.

    A file other than an `index.md` starts with a frontmatter that has `type`,
    `title` and `description`.
    """

    op: Required[Literal["put"]]

    path: Required[str]

    expected_sha256: Optional[str]
    """The `sha256` of the file as you read it. Leave it out for a new file."""


class BrainFileChangeDelete(TypedDict, total=False):
    """Delete a file."""

    expected_sha256: Required[str]
    """The `sha256` of the file as you read it."""

    op: Required[Literal["delete"]]

    path: Required[str]


class BrainFileChangeMove(TypedDict, total=False):
    """Move or rename a file, without changing its text."""

    expected_sha256: Required[str]
    """The `sha256` of the file as you read it."""

    new_path: Required[str]

    op: Required[Literal["move"]]

    path: Required[str]


BrainFileChange: TypeAlias = Union[BrainFileChangePut, BrainFileChangeDelete, BrainFileChangeMove]
"""One change of an edit: write, delete or move a file."""
