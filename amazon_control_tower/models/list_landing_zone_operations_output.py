from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .landing_zone_operation_summary import LandingZoneOperationSummary, LandingZoneOperationSummaryDict


class ListLandingZoneOperationsOutput(SdkBaseModel):
    landing_zone_operations: list[LandingZoneOperationSummary] = Field(alias="landingZoneOperations")
    """Lists landing zone operations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Retrieves the next page of results. If the string is empty, the response is the end of the results."""


class ListLandingZoneOperationsOutputDict(TypedDict):
    landing_zone_operations: list[LandingZoneOperationSummaryDict]
    next_token: NotRequired[str]
