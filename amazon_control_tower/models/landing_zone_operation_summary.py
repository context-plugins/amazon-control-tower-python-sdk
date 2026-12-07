from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation_type_landing_zone_operation_summary import OperationTypeLandingZoneOperationSummaryOrStr
from .enums.status_landing_zone_operation_summary import StatusLandingZoneOperationSummaryOrStr


class LandingZoneOperationSummary(SdkBaseModel):
    operation_type: Optional[OperationTypeLandingZoneOperationSummaryOrStr] = Field(
        default=UNSET, alias="operationType"
    )
    """The type of the landing zone operation."""

    operation_identifier: Optional[str] = Field(default=UNSET, alias="operationIdentifier")
    """The operationIdentifier of the landing zone operation."""

    status: Optional[StatusLandingZoneOperationSummaryOrStr] = UNSET
    """The status of the landing zone operation."""


class LandingZoneOperationSummaryDict(TypedDict):
    operation_type: NotRequired[OperationTypeLandingZoneOperationSummaryOrStr]
    operation_identifier: NotRequired[str]
    status: NotRequired[StatusLandingZoneOperationSummaryOrStr]
