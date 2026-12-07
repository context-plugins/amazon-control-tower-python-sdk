from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResetEnabledControlRequest(SdkBaseModel):
    enabled_control_identifier: str = Field(alias="enabledControlIdentifier")
    """The ARN of the enabled control to be reset."""


class ResetEnabledControlRequestDict(TypedDict):
    enabled_control_identifier: str
