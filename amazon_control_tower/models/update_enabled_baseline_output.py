from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateEnabledBaselineOutput(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """The ID (in UUID format) of the asynchronous UpdateEnabledBaseline operation. This operationIdentifier is used to
    track status through calls to the GetBaselineOperation API."""


class UpdateEnabledBaselineOutputDict(TypedDict):
    operation_identifier: str
