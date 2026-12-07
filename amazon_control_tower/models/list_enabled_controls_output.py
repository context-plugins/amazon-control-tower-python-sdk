from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_control_summary import EnabledControlSummary, EnabledControlSummaryDict


class ListEnabledControlsOutput(SdkBaseModel):
    enabled_controls: list[EnabledControlSummary] = Field(alias="enabledControls")
    """Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the
    accounts it contains."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Retrieves the next page of results. If the string is empty, the response is the end of the results."""


class ListEnabledControlsOutputDict(TypedDict):
    enabled_controls: list[EnabledControlSummaryDict]
    next_token: NotRequired[str]
