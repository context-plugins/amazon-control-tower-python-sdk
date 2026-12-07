from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_operation_summary import ControlOperationSummary, ControlOperationSummaryDict


class ListControlOperationsOutput(SdkBaseModel):
    control_operations: list[ControlOperationSummary] = Field(alias="controlOperations")
    """Returns a list of output from control operations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""


class ListControlOperationsOutputDict(TypedDict):
    control_operations: list[ControlOperationSummaryDict]
    next_token: NotRequired[str]
