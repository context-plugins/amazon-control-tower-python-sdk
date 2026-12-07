from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_control_parameter import EnabledControlParameter, EnabledControlParameterDict


class EnableControlRequest(SdkBaseModel):
    control_identifier: str = Field(alias="controlIdentifier")
    """The ARN of the control. Only Strongly recommended and Elective controls are permitted, with the exception of the
    Region deny control. For information on how to find the controlIdentifier, see the overview page."""

    target_identifier: str = Field(alias="targetIdentifier")
    """The ARN of the organizational unit. For information on how to find the targetIdentifier, see the overview
    page."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to be applied to the EnabledControl resource."""

    parameters: Optional[list[EnabledControlParameter]] = UNSET
    """A list of input parameter values, which are specified to configure the control when you enable it."""


class EnableControlRequestDict(TypedDict):
    control_identifier: str
    target_identifier: str
    tags: NotRequired[dict[str, str]]
    parameters: NotRequired[list[EnabledControlParameterDict]]
