from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .landing_zone_summary import LandingZoneSummary, LandingZoneSummaryDict


class ListLandingZonesOutput(SdkBaseModel):
    landing_zones: list[LandingZoneSummary] = Field(alias="landingZones")
    """The ARN of the landing zone."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Retrieves the next page of results. If the string is empty, the response is the end of the results."""


class ListLandingZonesOutputDict(TypedDict):
    landing_zones: list[LandingZoneSummaryDict]
    next_token: NotRequired[str]
