from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLandingZoneOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """&gt;A unique identifier assigned to a DeleteLandingZone operation. You can use this identifier as an input
    parameter of GetLandingZoneOperation to check the operation's status."""


class DeleteLandingZoneOutputDict(TypedDict):
    operation_identifier: str
