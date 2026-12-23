from typing import List, Optional

from .._models import BaseModel

__all__ = ["BrainRestoreResponse"]


class BrainRestoreResponse(BaseModel):
    version_id: str
    """The new, current version."""

    auto_update: Optional[bool] = None
    """Whether the Brain still updates itself.

    Restoring over an automatic update turns the updates off. `None` when it could
    not be read.
    """

    flagged_files: Optional[List[str]] = None
    """Files of the new version whose text reads like an order to an assistant.

    Check where that text came from. `None` when it could not be read.
    """
