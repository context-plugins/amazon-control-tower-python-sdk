from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_type_aws_control_tower_controls_api import OperationTypeAwsControlTowerControlsApiOrStr
from .enums.status_aws_control_tower_controls_api import StatusAwsControlTowerControlsApiOrStr


class ControlOperation(SdkBaseModel):
    operation_type: Optional[OperationTypeAwsControlTowerControlsApiOrStr] = Field(default=UNSET, alias="operationType")
    """One of ENABLE_CONTROL or DISABLE_CONTROL."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time that the operation began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time that the operation finished."""

    status: Optional[StatusAwsControlTowerControlsApiOrStr] = UNSET
    """One of IN_PROGRESS, SUCEEDED, or FAILED."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """If the operation result is FAILED, this string contains a message explaining why the operation failed."""

    operation_identifier: Optional[str] = Field(default=UNSET, alias="operationIdentifier")
    """The identifier of the specified operation."""

    control_identifier: Optional[str] = Field(default=UNSET, alias="controlIdentifier")
    """The controlIdentifier of the control for the operation."""

    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The target upon which the control operation is working."""

    enabled_control_identifier: Optional[str] = Field(default=UNSET, alias="enabledControlIdentifier")
    """The controlIdentifier of the enabled control."""


class ControlOperationDict(TypedDict):
    operation_type: NotRequired[OperationTypeAwsControlTowerControlsApiOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsControlTowerControlsApiOrStr]
    status_message: NotRequired[str]
    operation_identifier: NotRequired[str]
    control_identifier: NotRequired[str]
    target_identifier: NotRequired[str]
    enabled_control_identifier: NotRequired[str]
