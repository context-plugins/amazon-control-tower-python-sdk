from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remediation_type import RemediationTypeOrStr


class CreateLandingzoneRequest(SdkBaseModel):
    version: str
    """The landing zone version, for example, 3.0."""

    remediation_types: Optional[list[RemediationTypeOrStr]] = Field(default=UNSET, alias="remediationTypes")
    """Specifies the types of remediation actions to apply when creating the landing zone, such as automatic drift
    correction or compliance enforcement."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to be applied to the landing zone."""

    manifest: Optional[dict[str, Any]] = UNSET
    """The manifest JSON file is a text file that describes your Amazon Web Services resources. For examples, review
    Launch your landing zone."""


class CreateLandingzoneRequestDict(TypedDict):
    version: str
    remediation_types: NotRequired[list[RemediationTypeOrStr]]
    tags: NotRequired[dict[str, str]]
    manifest: NotRequired[dict[str, Any]]
