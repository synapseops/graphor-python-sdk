from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["BrainFileEntry"]


class BrainFileEntry(BaseModel):
    """A folder or a file of a Brain. A folder has only its `path`."""

    path: str

    type: Literal["folder", "file"]

    concept_type: Optional[str] = None
    """
    `Source Card` describes one source, `Topic` sums up several, and `Source List`
    names sources that are not filed yet. `None` for an index.
    """

    description: Optional[str] = None

    sha256: Optional[str] = None
    """The file's hash, which an edit of it sends back as `expected_sha256`."""

    size: Optional[int] = None
    """Bytes."""

    title: Optional[str] = None
