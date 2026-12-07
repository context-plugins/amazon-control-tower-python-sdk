from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drift_status_summary import DriftStatusSummary, DriftStatusSummaryDict
from .enablement_status_summary import EnablementStatusSummary, EnablementStatusSummaryDict


class EnabledControlSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the enabled control."""

    control_identifier: Optional[str] = Field(default=UNSET, alias="controlIdentifier")
    """The controlIdentifier of the enabled control."""

    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The ARN of the organizational unit."""

    status_summary: Optional[EnablementStatusSummary] = Field(default=UNSET, alias="statusSummary")
    drift_status_summary: Optional[DriftStatusSummary] = Field(default=UNSET, alias="driftStatusSummary")
    parent_identifier: Optional[str] = Field(default=UNSET, alias="parentIdentifier")
    """The ARN of the parent enabled control from which this control inherits its configuration, if applicable."""


class EnabledControlSummaryDict(TypedDict):
    arn: NotRequired[str]
    control_identifier: NotRequired[str]
    target_identifier: NotRequired[str]
    status_summary: NotRequired[EnablementStatusSummaryDict]
    drift_status_summary: NotRequired[DriftStatusSummaryDict]
    parent_identifier: NotRequired[str]
