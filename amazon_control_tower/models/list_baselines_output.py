from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .baseline_summary import BaselineSummary, BaselineSummaryDict


class ListBaselinesOutput(SdkBaseModel):
    baselines: list[BaselineSummary]
    """A list of Baseline object details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""


class ListBaselinesOutputDict(TypedDict):
    baselines: list[BaselineSummaryDict]
    next_token: NotRequired[str]
