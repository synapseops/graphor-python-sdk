from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["BrainRestoreParams"]


class BrainRestoreParams(TypedDict, total=False):
    brain_id: Required[str]
    """The Brain of the version."""

    expected_version_id: Required[str]
    """The version that you believe is current.

    If another one is, nothing is restored.
    """
