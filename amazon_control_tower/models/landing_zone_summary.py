from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LandingZoneSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the landing zone."""


class LandingZoneSummaryDict(TypedDict):
    arn: NotRequired[str]
