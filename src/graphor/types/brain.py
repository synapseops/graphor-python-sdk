from typing import Optional

from .._models import BaseModel
from .brain_build import BrainBuild

__all__ = ["Brain"]


class Brain(BaseModel):
    """A Brain: a map of the project's sources, written as Markdown files."""

    id: str

    ask_available: bool
    """Whether `sources.ask()` accepts this Brain's id as `brain_id`."""

    build: BrainBuild

    created_at: str

    file_count: int
    """Files in the current version."""

    name: str

    updated_at: str

    description: Optional[str] = None

    previous_version_id: Optional[str] = None
    """The version that the current one replaced."""

    version_id: Optional[str] = None
    """The current version; `None` until the first build ends."""
