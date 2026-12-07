from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEnabledControlRequest(SdkBaseModel):
    enabled_control_identifier: str = Field(alias="enabledControlIdentifier")
    """The controlIdentifier of the enabled control."""


class GetEnabledControlRequestDict(TypedDict):
    enabled_control_identifier: str
