from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BaselineSummary(SdkBaseModel):
    arn: str
    """The full ARN of a Baseline."""

    name: str
    """The human-readable name of a Baseline."""

    description: Optional[str] = UNSET
    """A summary description of a Baseline."""


class BaselineSummaryDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
