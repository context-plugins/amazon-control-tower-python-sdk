from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_parameter import EnabledBaselineParameter, EnabledBaselineParameterDict


class EnableBaselineRequest(SdkBaseModel):
    baseline_version: str = Field(alias="baselineVersion")
    """The specific version to be enabled of the specified baseline."""

    parameters: Optional[list[EnabledBaselineParameter]] = UNSET
    """A list of key-value objects that specify enablement parameters, where key is a string and value is a document of
    any type."""

    baseline_identifier: str = Field(alias="baselineIdentifier")
    """The ARN of the baseline to be enabled."""

    target_identifier: str = Field(alias="targetIdentifier")
    """The ARN of the target on which the baseline will be enabled. Only OUs are supported as targets."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags associated with input to EnableBaseline."""


class EnableBaselineRequestDict(TypedDict):
    baseline_version: str
    parameters: NotRequired[list[EnabledBaselineParameterDict]]
    baseline_identifier: str
    target_identifier: str
    tags: NotRequired[dict[str, str]]
