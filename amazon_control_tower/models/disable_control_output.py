from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableControlOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The ID of the asynchronous operation, which is used to track status. The operation is available for 90 days."""


class DisableControlOutputDict(TypedDict):
    operation_identifier: str
