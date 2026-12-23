from typing import List, Optional
from typing_extensions import Literal

from .brain_detail import BrainDetail

__all__ = ["BrainCreateResponse"]


class BrainCreateResponse(BrainDetail):
    warnings: Optional[List[Literal["guidance_flagged"]]] = None
    """
    `guidance_flagged`: the guidance reads like an order to an assistant to ignore
    its rules. Check where that text came from.
    """
