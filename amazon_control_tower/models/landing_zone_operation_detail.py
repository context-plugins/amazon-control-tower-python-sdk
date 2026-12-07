from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_type_aws_control_tower_landing_zones_api import OperationTypeAwsControlTowerLandingZonesApiOrStr
from .enums.status_aws_control_tower_landing_zones_api import StatusAwsControlTowerLandingZonesApiOrStr


class LandingZoneOperationDetail(SdkBaseModel):
    operation_type: Optional[OperationTypeAwsControlTowerLandingZonesApiOrStr] = Field(
        default=UNSET, alias="operationType"
    )
    """The landing zone operation type. Valid values: DELETE: The DeleteLandingZone operation. CREATE: The
    CreateLandingZone operation. UPDATE: The UpdateLandingZone operation. RESET: The ResetLandingZone operation."""

    operation_identifier: Optional[str] = Field(default=UNSET, alias="operationIdentifier")
    """The operationIdentifier of the landing zone operation."""

    status: Optional[StatusAwsControlTowerLandingZonesApiOrStr] = UNSET
    """Valid values: SUCCEEDED: The landing zone operation succeeded. IN_PROGRESS: The landing zone operation is in
    progress. FAILED: The landing zone operation failed."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The landing zone operation start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The landing zone operation end time."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """If the operation result is FAILED, this string contains a message explaining why the operation failed."""


class LandingZoneOperationDetailDict(TypedDict):
    operation_type: NotRequired[OperationTypeAwsControlTowerLandingZonesApiOrStr]
    operation_identifier: NotRequired[str]
    status: NotRequired[StatusAwsControlTowerLandingZonesApiOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status_message: NotRequired[str]
