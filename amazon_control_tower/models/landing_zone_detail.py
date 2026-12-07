from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remediation_type import RemediationTypeOrStr
from .enums.status_landing_zone_detail import StatusLandingZoneDetailOrStr
from .landing_zone_drift_status_summary import LandingZoneDriftStatusSummary, LandingZoneDriftStatusSummaryDict


class LandingZoneDetail(SdkBaseModel):
    version: str
    """The landing zone's current deployed version."""

    remediation_types: Optional[list[RemediationTypeOrStr]] = Field(default=UNSET, alias="remediationTypes")
    """The types of remediation actions configured for the landing zone, such as automatic drift correction or
    compliance enforcement."""

    arn: Optional[str] = UNSET
    """The ARN of the landing zone."""

    status: Optional[StatusLandingZoneDetailOrStr] = UNSET
    """The landing zone deployment status. One of ACTIVE, PROCESSING, FAILED."""

    latest_available_version: Optional[str] = Field(default=UNSET, alias="latestAvailableVersion")
    """The latest available version of the landing zone."""

    drift_status: Optional[LandingZoneDriftStatusSummary] = Field(default=UNSET, alias="driftStatus")
    manifest: dict[str, Any]
    """The landing zone manifest JSON text file that specifies the landing zone configurations."""


class LandingZoneDetailDict(TypedDict):
    version: str
    remediation_types: NotRequired[list[RemediationTypeOrStr]]
    arn: NotRequired[str]
    status: NotRequired[StatusLandingZoneDetailOrStr]
    latest_available_version: NotRequired[str]
    drift_status: NotRequired[LandingZoneDriftStatusSummaryDict]
    manifest: dict[str, Any]
