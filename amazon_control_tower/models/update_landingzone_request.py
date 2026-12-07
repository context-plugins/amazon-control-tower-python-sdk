from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remediation_type import RemediationTypeOrStr


class UpdateLandingzoneRequest(SdkBaseModel):
    version: str
    """The landing zone version, for example, 3.2."""

    remediation_types: Optional[list[RemediationTypeOrStr]] = Field(default=UNSET, alias="remediationTypes")
    """Specifies the types of remediation actions to apply when updating the landing zone configuration."""

    landing_zone_identifier: str = Field(alias="landingZoneIdentifier")
    """The unique identifier of the landing zone."""

    manifest: Optional[dict[str, Any]] = UNSET
    """The manifest file (JSON) is a text file that describes your Amazon Web Services resources. For an example, review
    Launch your landing zone. The example manifest file contains each of the available parameters. The schema for the
    landing zone's JSON manifest file is not published, by design."""


class UpdateLandingzoneRequestDict(TypedDict):
    version: str
    remediation_types: NotRequired[list[RemediationTypeOrStr]]
    landing_zone_identifier: str
    manifest: NotRequired[dict[str, Any]]
