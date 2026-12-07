from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResetLandingZoneOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """A unique identifier assigned to a ResetLandingZone operation. You can use this identifier as an input parameter
    of GetLandingZoneOperation to check the operation's status."""


class ResetLandingZoneOutputDict(TypedDict):
    operation_identifier: str
