from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_parameter import EnabledBaselineParameter, EnabledBaselineParameterDict


class UpdateEnabledBaselineRequest(SdkBaseModel):
    baseline_version: str = Field(alias="baselineVersion")
    """Specifies the new Baseline version, to which the EnabledBaseline should be updated."""

    parameters: Optional[list[EnabledBaselineParameter]] = UNSET
    """Parameters to apply when making an update."""

    enabled_baseline_identifier: str = Field(alias="enabledBaselineIdentifier")
    """Specifies the EnabledBaseline resource to be updated."""


class UpdateEnabledBaselineRequestDict(TypedDict):
    baseline_version: str
    parameters: NotRequired[list[EnabledBaselineParameterDict]]
    enabled_baseline_identifier: str
