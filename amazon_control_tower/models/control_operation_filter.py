from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.control_operation_type import ControlOperationTypeOrStr
from .enums.status_control_operation_filter import StatusControlOperationFilterOrStr


class ControlOperationFilter(SdkBaseModel):
    control_identifiers: Optional[list[str]] = Field(default=UNSET, alias="controlIdentifiers")
    """The set of controlIdentifier returned by the filter."""

    target_identifiers: Optional[list[str]] = Field(default=UNSET, alias="targetIdentifiers")
    """The set of targetIdentifier objects returned by the filter."""

    enabled_control_identifiers: Optional[list[str]] = Field(default=UNSET, alias="enabledControlIdentifiers")
    """The set controlIdentifier of enabled controls selected by the filter."""

    statuses: Optional[list[StatusControlOperationFilterOrStr]] = UNSET
    """Lists the status of control operations."""

    control_operation_types: Optional[list[ControlOperationTypeOrStr]] = Field(
        default=UNSET, alias="controlOperationTypes"
    )
    """The set of ControlOperation objects returned by the filter."""


class ControlOperationFilterDict(TypedDict):
    control_identifiers: NotRequired[list[str]]
    target_identifiers: NotRequired[list[str]]
    enabled_control_identifiers: NotRequired[list[str]]
    statuses: NotRequired[list[StatusControlOperationFilterOrStr]]
    control_operation_types: NotRequired[list[ControlOperationTypeOrStr]]
