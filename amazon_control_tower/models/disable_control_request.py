from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableControlRequest(SdkBaseModel):
    control_identifier: Optional[str] = Field(default=UNSET, alias="controlIdentifier")
    """The ARN of the control. Only Strongly recommended and Elective controls are permitted, with the exception of the
    Region deny control. For information on how to find the controlIdentifier, see the overview page."""

    target_identifier: Optional[str] = Field(default=UNSET, alias="targetIdentifier")
    """The ARN of the organizational unit. For information on how to find the targetIdentifier, see the overview
    page."""

    enabled_control_identifier: Optional[str] = Field(default=UNSET, alias="enabledControlIdentifier")
    """The ARN of the enabled control to be disabled, which uniquely identifies the control instance on the target
    organizational unit."""


class DisableControlRequestDict(TypedDict):
    control_identifier: NotRequired[str]
    target_identifier: NotRequired[str]
    enabled_control_identifier: NotRequired[str]
