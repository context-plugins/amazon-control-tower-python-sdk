from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_summary import EnabledBaselineSummary, EnabledBaselineSummaryDict


class ListEnabledBaselinesOutput(SdkBaseModel):
    enabled_baselines: list[EnabledBaselineSummary] = Field(alias="enabledBaselines")
    """Retuens a list of summaries of EnabledBaseline resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""


class ListEnabledBaselinesOutputDict(TypedDict):
    enabled_baselines: list[EnabledBaselineSummaryDict]
    next_token: NotRequired[str]
