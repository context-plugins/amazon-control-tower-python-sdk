from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_landing_zone_drift_status_summary import StatusLandingZoneDriftStatusSummaryOrStr


class LandingZoneDriftStatusSummary(SdkBaseModel):
    status: Optional[StatusLandingZoneDriftStatusSummaryOrStr] = UNSET
    """The drift status of the landing zone. Valid values: DRIFTED: The landing zone deployed in this configuration does
    not match the configuration that Amazon Web Services Control Tower expected. IN_SYNC: The landing zone deployed in
    this configuration matches the configuration that Amazon Web Services Control Tower expected."""


class LandingZoneDriftStatusSummaryDict(TypedDict):
    status: NotRequired[StatusLandingZoneDriftStatusSummaryOrStr]
