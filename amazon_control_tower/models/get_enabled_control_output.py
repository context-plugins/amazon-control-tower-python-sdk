from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enabled_control_details import EnabledControlDetails, EnabledControlDetailsDict


class GetEnabledControlOutput(SdkBaseModel):
    enabled_control_details: EnabledControlDetails = Field(alias="enabledControlDetails")


class GetEnabledControlOutputDict(TypedDict):
    enabled_control_details: EnabledControlDetailsDict
