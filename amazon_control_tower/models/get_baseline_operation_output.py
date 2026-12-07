from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .baseline_operation import BaselineOperation, BaselineOperationDict


class GetBaselineOperationOutput(SdkBaseModel):
    baseline_operation: BaselineOperation = Field(alias="baselineOperation")


class GetBaselineOperationOutputDict(TypedDict):
    baseline_operation: BaselineOperationDict
