from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .brain_file_change import BrainFileChange

__all__ = ["BrainEditParams"]


class BrainEditParams(TypedDict, total=False):
    changes: Required[Iterable[BrainFileChange]]
