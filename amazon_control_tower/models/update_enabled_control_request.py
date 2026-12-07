from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enabled_control_parameter import EnabledControlParameter, EnabledControlParameterDict


class UpdateEnabledControlRequest(SdkBaseModel):
    parameters: list[EnabledControlParameter]
    """A key/value pair, where Key is of type String and Value is of type Document."""

    enabled_control_identifier: str = Field(alias="enabledControlIdentifier")
    """The ARN of the enabled control that will be updated."""


class UpdateEnabledControlRequestDict(TypedDict):
    parameters: list[EnabledControlParameterDict]
    enabled_control_identifier: str
