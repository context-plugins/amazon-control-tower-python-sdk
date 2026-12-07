from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableBaselineRequest(SdkBaseModel):
    enabled_baseline_identifier: str = Field(alias="enabledBaselineIdentifier")
    """Identifier of the EnabledBaseline resource to be deactivated, in ARN format."""


class DisableBaselineRequestDict(TypedDict):
    enabled_baseline_identifier: str
