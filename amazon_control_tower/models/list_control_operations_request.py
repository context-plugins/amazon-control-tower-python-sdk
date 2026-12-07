from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_operation_filter import ControlOperationFilter, ControlOperationFilterDict


class ListControlOperationsRequest(SdkBaseModel):
    filter: Optional[ControlOperationFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to be shown."""


class ListControlOperationsRequestDict(TypedDict):
    filter: NotRequired[ControlOperationFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
