from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["BrainBuildParams"]


class BrainBuildParams(TypedDict, total=False):
    mode: Required[Literal["update", "from_scratch"]]
    """
    `update` works on what changed and keeps the files that people edited;
    `from_scratch` writes everything again, and is the only mode of a Brain's first
    build.
    """
