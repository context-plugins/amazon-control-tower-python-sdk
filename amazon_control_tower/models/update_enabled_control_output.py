from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateEnabledControlOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The operation identifier for this UpdateEnabledControl operation."""


class UpdateEnabledControlOutputDict(TypedDict):
    operation_identifier: str
