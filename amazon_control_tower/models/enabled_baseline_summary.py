from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_drift_status_summary import (
    EnabledBaselineDriftStatusSummary,
    EnabledBaselineDriftStatusSummaryDict,
)
from .enablement_status_summary import EnablementStatusSummary, EnablementStatusSummaryDict


class EnabledBaselineSummary(SdkBaseModel):
    arn: str
    """The ARN of the EnabledBaseline resource"""

    baseline_identifier: str = Field(alias="baselineIdentifier")
    """The specific baseline that is enabled as part of the EnabledBaseline resource."""

    baseline_version: Optional[str] = Field(default=UNSET, alias="baselineVersion")
    """The enabled version of the baseline."""

    drift_status_summary: Optional[EnabledBaselineDriftStatusSummary] = Field(default=UNSET, alias="driftStatusSummary")
    target_identifier: str = Field(alias="targetIdentifier")
    """The target upon which the baseline is enabled."""

    parent_identifier: Optional[str] = Field(default=UNSET, alias="parentIdentifier")
    """An ARN that represents an object returned by ListEnabledBaseline, to describe an enabled baseline."""

    status_summary: EnablementStatusSummary = Field(alias="statusSummary")


class EnabledBaselineSummaryDict(TypedDict):
    arn: str
    baseline_identifier: str
    baseline_version: NotRequired[str]
    drift_status_summary: NotRequired[EnabledBaselineDriftStatusSummaryDict]
    target_identifier: str
    parent_identifier: NotRequired[str]
    status_summary: EnablementStatusSummaryDict
