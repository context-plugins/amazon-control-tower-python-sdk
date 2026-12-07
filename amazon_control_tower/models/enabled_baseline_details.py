from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_drift_status_summary import (
    EnabledBaselineDriftStatusSummary,
    EnabledBaselineDriftStatusSummaryDict,
)
from .enabled_baseline_parameter_summary import EnabledBaselineParameterSummary, EnabledBaselineParameterSummaryDict
from .enablement_status_summary import EnablementStatusSummary, EnablementStatusSummaryDict


class EnabledBaselineDetails(SdkBaseModel):
    arn: str
    """The ARN of the EnabledBaseline resource."""

    baseline_identifier: str = Field(alias="baselineIdentifier")
    """The specific Baseline enabled as part of the EnabledBaseline resource."""

    baseline_version: Optional[str] = Field(default=UNSET, alias="baselineVersion")
    """The enabled version of the Baseline."""

    drift_status_summary: Optional[EnabledBaselineDriftStatusSummary] = Field(default=UNSET, alias="driftStatusSummary")
    target_identifier: str = Field(alias="targetIdentifier")
    """The target on which to enable the Baseline."""

    parent_identifier: Optional[str] = Field(default=UNSET, alias="parentIdentifier")
    """An ARN that represents the parent EnabledBaseline at the Organizational Unit (OU) level, from which the child
    EnabledBaseline inherits its configuration. The value is returned by GetEnabledBaseline."""

    status_summary: EnablementStatusSummary = Field(alias="statusSummary")
    parameters: Optional[list[EnabledBaselineParameterSummary]] = UNSET
    """Shows the parameters that are applied when enabling this Baseline."""


class EnabledBaselineDetailsDict(TypedDict):
    arn: str
    baseline_identifier: str
    baseline_version: NotRequired[str]
    drift_status_summary: NotRequired[EnabledBaselineDriftStatusSummaryDict]
    target_identifier: str
    parent_identifier: NotRequired[str]
    status_summary: EnablementStatusSummaryDict
    parameters: NotRequired[list[EnabledBaselineParameterSummaryDict]]
