from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateLandingZoneOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """A unique identifier assigned to a UpdateLandingZone operation. You can use this identifier as an input of
    GetLandingZoneOperation to check the operation's status."""


class UpdateLandingZoneOutputDict(TypedDict):
    operation_identifier: str
