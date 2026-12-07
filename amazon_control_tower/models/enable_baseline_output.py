from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnableBaselineOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The ID (in UUID format) of the asynchronous EnableBaseline operation. This operationIdentifier is used to track
    status through calls to the GetBaselineOperation API."""

    arn: str
    """The ARN of the EnabledBaseline resource."""


class EnableBaselineOutputDict(TypedDict):
    operation_identifier: str
    arn: str
