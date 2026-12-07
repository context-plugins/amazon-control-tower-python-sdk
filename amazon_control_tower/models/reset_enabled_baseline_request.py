from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResetEnabledBaselineRequest(SdkBaseModel):
    enabled_baseline_identifier: str = Field(alias="enabledBaselineIdentifier")
    """Specifies the ID of the EnabledBaseline resource to be re-enabled, in ARN format."""


class ResetEnabledBaselineRequestDict(TypedDict):
    enabled_baseline_identifier: str
