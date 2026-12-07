from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .control_operation import ControlOperation, ControlOperationDict


class GetControlOperationOutput(SdkBaseModel):
    control_operation: ControlOperation = Field(alias="controlOperation")


class GetControlOperationOutputDict(TypedDict):
    control_operation: ControlOperationDict
