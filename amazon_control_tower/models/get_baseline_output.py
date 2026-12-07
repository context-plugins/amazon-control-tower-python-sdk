from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBaselineOutput(SdkBaseModel):
    arn: str
    """The baseline ARN."""

    name: str
    """A user-friendly name for the baseline."""

    description: Optional[str] = UNSET
    """A description of the baseline."""


class GetBaselineOutputDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
