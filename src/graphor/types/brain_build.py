from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["BrainBuild"]


class BrainBuild(BaseModel):
    """The Brain's last build, or the one in progress."""

    status: Literal["idle", "queued", "running", "failed", "cancelled"]
    """`queued` and `running` are in progress.

    `idle` means that the last build ended well, or that the Brain was never built.
    """

    id: Optional[str] = None
    """`None` when the Brain was never built. A new build has a new one."""

    error: Optional[str] = None
    """Why the last build failed, as a code."""

    mode: Optional[str] = None
    """`update` or `from_scratch`, while the build is known."""

    origin: Optional[Literal["api"]] = None
    """`api` when an API key started it."""

    phase: Optional[str] = None
    """The step a build in progress is at."""
