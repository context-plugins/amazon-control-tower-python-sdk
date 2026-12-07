from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEnabledBaselineRequest(SdkBaseModel):
    enabled_baseline_identifier: str = Field(alias="enabledBaselineIdentifier")
    """Identifier of the EnabledBaseline resource to be retrieved, in ARN format."""


class GetEnabledBaselineRequestDict(TypedDict):
    enabled_baseline_identifier: str
