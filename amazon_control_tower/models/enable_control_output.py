from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableControlOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The ID of the asynchronous operation, which is used to track status. The operation is available for 90 days."""

    arn: Optional[str] = UNSET
    """The ARN of the EnabledControl resource."""


class EnableControlOutputDict(TypedDict):
    operation_identifier: str
    arn: NotRequired[str]
