from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["BrainEditResponse"]


class BrainEditResponse(BaseModel):
    created: bool
    """False when the changes left every file as it was."""

    files: Dict[str, Optional[str]]
    """Each changed path with its new `sha256`; `None` when it is gone."""

    version_id: str

    flagged_files: Optional[List[str]] = None
    """Files of the new version whose text reads like an order to an assistant.

    Check where that text came from. `None` when it could not be read.
    """

    warnings: Optional[List[Literal["index_frozen"]]] = None
    """
    `index_frozen`: the root `index.md` is now yours, so updates stop rewriting it
    and it can grow old. A build from scratch writes it again.
    """
