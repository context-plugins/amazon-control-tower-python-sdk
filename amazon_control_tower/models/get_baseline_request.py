from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBaselineRequest(SdkBaseModel):
    baseline_identifier: str = Field(alias="baselineIdentifier")
    """The ARN of the Baseline resource to be retrieved."""


class GetBaselineRequestDict(TypedDict):
    baseline_identifier: str
