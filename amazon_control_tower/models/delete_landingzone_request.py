from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLandingzoneRequest(SdkBaseModel):
    landing_zone_identifier: str = Field(alias="landingZoneIdentifier")
    """The unique identifier of the landing zone."""


class DeleteLandingzoneRequestDict(TypedDict):
    landing_zone_identifier: str
