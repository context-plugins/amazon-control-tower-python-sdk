from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drift_status_summary import DriftStatusSummary, DriftStatusSummaryDict
from .enabled_control_parameter_summary import EnabledControlParameterSummary, EnabledControlParameterSummaryDict
from .enablement_status_summary import EnablementStatusSummary, EnablementStatusSummaryDict
from .region import Region, RegionDict


class EnabledControlDetails(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the enabled control."""

    control_identifier: Optional[str] = Field(default=UNSET, alias="controlIdentifier")
    """The control identifier of the enabled control. For information on how to find the controlIdentifier, see the
    overview page."""

    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The ARN of the organizational unit. For information on how to find the targetIdentifier, see the overview
    page."""

    status_summary: Optional[EnablementStatusSummary] = Field(default=UNSET, alias="statusSummary")
    drift_status_summary: Optional[DriftStatusSummary] = Field(default=UNSET, alias="driftStatusSummary")
    parent_identifier: Optional[str] = Field(default=UNSET, alias="parentIdentifier")
    """The ARN of the parent enabled control from which this control inherits its configuration, if applicable."""

    target_regions: Optional[list[Region]] = Field(default=UNSET, alias="targetRegions")
    """Target Amazon Web Services Regions for the enabled control."""

    parameters: Optional[list[EnabledControlParameterSummary]] = UNSET
    """Array of EnabledControlParameter objects."""


class EnabledControlDetailsDict(TypedDict):
    arn: NotRequired[str]
    control_identifier: NotRequired[str]
    target_identifier: NotRequired[str]
    status_summary: NotRequired[EnablementStatusSummaryDict]
    drift_status_summary: NotRequired[DriftStatusSummaryDict]
    parent_identifier: NotRequired[str]
    target_regions: NotRequired[list[RegionDict]]
    parameters: NotRequired[list[EnabledControlParameterSummaryDict]]
