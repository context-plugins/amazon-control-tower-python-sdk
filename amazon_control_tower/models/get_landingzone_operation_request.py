from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLandingzoneOperationRequest(SdkBaseModel):
    operation_identifier: str = Field(alias="operationIdentifier")
    """A unique identifier assigned to a landing zone operation."""


class GetLandingzoneOperationRequestDict(TypedDict):
    operation_identifier: str
