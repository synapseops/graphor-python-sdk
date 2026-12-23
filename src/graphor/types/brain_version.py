from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["BrainVersion"]


class BrainVersion(BaseModel):
    id: str

    created_at: str

    current: bool

    file_count: int

    kind: Literal["build", "edit", "restore"]

    origin: Optional[Literal["api"]] = None
    """`api` when an API key made it; `None` for the web app and automatic updates."""
