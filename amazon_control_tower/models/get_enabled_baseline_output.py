from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_details import EnabledBaselineDetails, EnabledBaselineDetailsDict


class GetEnabledBaselineOutput(SdkBaseModel):
    enabled_baseline_details: Optional[EnabledBaselineDetails] = Field(default=UNSET, alias="enabledBaselineDetails")


class GetEnabledBaselineOutputDict(TypedDict):
    enabled_baseline_details: NotRequired[EnabledBaselineDetailsDict]
