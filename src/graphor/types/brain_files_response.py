from typing import List, Optional

from .._models import BaseModel
from .brain_file_entry import BrainFileEntry

__all__ = ["BrainFilesResponse"]


class BrainFilesResponse(BaseModel):
    entries: List[BrainFileEntry]

    total: int
    """Entries under the path, on every page."""

    version_id: str

    next_offset: Optional[int] = None
    """The `offset` of the next page; `None` on the last one."""
