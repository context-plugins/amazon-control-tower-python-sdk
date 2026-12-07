from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLandingZoneOutput(SdkBaseModel):
    arn: str
    """The ARN of the landing zone resource."""

    operation_identifier: str = Field(alias="operationIdentifier")
    """A unique identifier assigned to a CreateLandingZone operation. You can use this identifier as an input of
    GetLandingZoneOperation to check the operation's status."""


class CreateLandingZoneOutputDict(TypedDict):
    arn: str
    operation_identifier: str
