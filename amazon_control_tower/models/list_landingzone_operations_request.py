from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .landing_zone_operation_filter import LandingZoneOperationFilter, LandingZoneOperationFilterDict


class ListLandingzoneOperationsRequest(SdkBaseModel):
    filter: Optional[LandingZoneOperationFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to continue the list from a previous API call with the same parameters."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """How many results to return per API call."""


class ListLandingzoneOperationsRequestDict(TypedDict):
    filter: NotRequired[LandingZoneOperationFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
