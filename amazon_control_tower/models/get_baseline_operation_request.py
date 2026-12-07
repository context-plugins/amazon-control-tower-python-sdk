from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBaselineOperationRequest(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The operation ID returned from mutating asynchronous APIs (Enable, Disable, Update, Reset)."""


class GetBaselineOperationRequestDict(TypedDict):
    operation_identifier: str
