from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["BrainFilesParams"]


class BrainFilesParams(TypedDict, total=False):
    depth: int
    """How many levels to list."""

    limit: int
    """Entries on a page (at most 500, default 200)."""

    offset: int

    path: str
    """A folder; left out, the whole Brain."""

    version_id: str
    """Read this version instead of the current one.

    Send the `version_id` of an earlier answer to stay on one version while a build
    replaces it.
    """
