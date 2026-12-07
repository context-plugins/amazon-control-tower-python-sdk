from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_type import OperationTypeOrStr
from .enums.status import StatusOrStr


class BaselineOperation(SdkBaseModel):
    operation_identifier: Optional[str] = Field(default=UNSET, alias="operationIdentifier")
    """The identifier of the specified operation."""

    operation_type: Optional[OperationTypeOrStr] = Field(default=UNSET, alias="operationType")
    """An enumerated type (enum) with possible values of ENABLE_BASELINE, DISABLE_BASELINE, UPDATE_ENABLED_BASELINE, or
    RESET_ENABLED_BASELINE."""

    status: Optional[StatusOrStr] = UNSET
    """An enumerated type (enum) with possible values of SUCCEEDED, FAILED, or IN_PROGRESS."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time of the operation, in ISO 8601 format."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end time of the operation (if applicable), in ISO 8601 format."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A status message that gives more information about the operation's status, if applicable."""


class BaselineOperationDict(TypedDict):
    operation_identifier: NotRequired[str]
    operation_type: NotRequired[OperationTypeOrStr]
    status: NotRequired[StatusOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status_message: NotRequired[str]
