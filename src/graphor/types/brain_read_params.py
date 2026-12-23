from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["BrainReadParams"]


class BrainReadParams(TypedDict, total=False):
    path: Required[str]
    """The file, such as `index.md`."""

    max_chars: int
    """Characters in the answer (1,000 to 100,000, the default)."""

    max_lines: int

    start_char: Optional[int]
    """Where to start inside `start_line`.

    `None` is not sent, so an answer's `next_start_char` can be passed as it is.
    """

    start_line: int
    """The first line to read (default 1)."""

    version_id: str
    """Read this version instead of the current one."""
