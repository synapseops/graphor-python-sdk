from typing import List

from .._models import BaseModel
from .brain_version import BrainVersion

__all__ = ["BrainVersionsResponse"]


class BrainVersionsResponse(BaseModel):
    versions: List[BrainVersion]
