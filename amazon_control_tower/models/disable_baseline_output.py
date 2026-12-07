from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableBaselineOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The ID (in UUID format) of the asynchronous DisableBaseline operation. This operationIdentifier is used to track
    status through calls to the GetBaselineOperation API."""


class DisableBaselineOutputDict(TypedDict):
    operation_identifier: str
