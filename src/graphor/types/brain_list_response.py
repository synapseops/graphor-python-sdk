from typing import List

from .brain import Brain
from .._models import BaseModel

__all__ = ["BrainListResponse"]


class BrainListResponse(BaseModel):
    brains: List[Brain]
