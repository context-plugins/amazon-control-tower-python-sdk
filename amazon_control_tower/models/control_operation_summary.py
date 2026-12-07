from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_type_control_operation_summary import OperationTypeControlOperationSummaryOrStr
from .enums.status_control_operation_summary import StatusControlOperationSummaryOrStr


class ControlOperationSummary(SdkBaseModel):
    operation_type: Optional[OperationTypeControlOperationSummaryOrStr] = Field(default=UNSET, alias="operationType")
    """The type of operation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time at which a control operation began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time at which the control operation was completed."""

    status: Optional[StatusControlOperationSummaryOrStr] = UNSET
    """The status of the specified control operation."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A speficic message displayed as part of the control status."""

    operation_identifier: Optional[str] = Field(default=UNSET, alias="operationIdentifier")
    """The unique identifier of a control operation."""

    control_identifier: Optional[str] = Field(default=UNSET, alias="controlIdentifier")
    """The controlIdentifier of a control."""

    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The unique identifier of the target of a control operation."""

    enabled_control_identifier: Optional[str] = Field(default=UNSET, alias="enabledControlIdentifier")
    """The controlIdentifier of an enabled control."""


class ControlOperationSummaryDict(TypedDict):
    operation_type: NotRequired[OperationTypeControlOperationSummaryOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusControlOperationSummaryOrStr]
    status_message: NotRequired[str]
    operation_identifier: NotRequired[str]
    control_identifier: NotRequired[str]
    target_identifier: NotRequired[str]
    enabled_control_identifier: NotRequired[str]
