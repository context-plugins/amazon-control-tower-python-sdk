from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .landing_zone_detail import LandingZoneDetail, LandingZoneDetailDict


class GetLandingZoneOutput(SdkBaseModel):
    landing_zone: LandingZoneDetail = Field(alias="landingZone")


class GetLandingZoneOutputDict(TypedDict):
    landing_zone: LandingZoneDetailDict
