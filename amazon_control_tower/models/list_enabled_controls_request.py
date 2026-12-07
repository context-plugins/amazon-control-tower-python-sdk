from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_control_filter import EnabledControlFilter, EnabledControlFilterDict


class ListEnabledControlsRequest(SdkBaseModel):
    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The ARN of the target. The value depends on the target type: Organizational unit (OU) – Specify the ARN of the
    OU. Account – Specify the ARN of the account. For information on how to find the targetIdentifier, see the overview
    page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to continue the list from a previous API call with the same parameters."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """How many results to return per API call."""

    filter: Optional[EnabledControlFilter] = UNSET
    include_children: Optional[bool] = Field(default=UNSET, alias="includeChildren")
    """Specifies whether to include enabled controls from child organizational units and child accounts in the
    response."""


class ListEnabledControlsRequestDict(TypedDict):
    target_identifier: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter: NotRequired[EnabledControlFilterDict]
    include_children: NotRequired[bool]
