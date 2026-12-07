from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .landing_zone_operation_detail import LandingZoneOperationDetail, LandingZoneOperationDetailDict


class GetLandingZoneOperationOutput(SdkBaseModel):
    operation_details: LandingZoneOperationDetail = Field(alias="operationDetails")


class GetLandingZoneOperationOutputDict(TypedDict):
    operation_details: LandingZoneOperationDetailDict
