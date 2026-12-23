from typing import List, Optional

from .brain import Brain

__all__ = ["BrainDetail"]


class BrainDetail(Brain):
    """A Brain with its settings."""

    auto_update: bool
    """Whether the Brain updates itself when sources change."""

    guidance: Optional[str] = None
    """What the builder follows in every build.

    It can be set only at creation, or in the web app.
    """

    source_folders: Optional[List[str]] = None
    """The folders the Brain covers; `None` is every source."""
