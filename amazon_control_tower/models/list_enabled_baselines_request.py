from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_filter import EnabledBaselineFilter, EnabledBaselineFilterDict


class ListEnabledBaselinesRequest(SdkBaseModel):
    filter: Optional[EnabledBaselineFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to be shown."""

    include_children: Optional[bool] = Field(default=UNSET, alias="includeChildren")
    """A value that can be set to include the child enabled baselines in responses. The default value is false."""


class ListEnabledBaselinesRequestDict(TypedDict):
    filter: NotRequired[EnabledBaselineFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    include_children: NotRequired[bool]
