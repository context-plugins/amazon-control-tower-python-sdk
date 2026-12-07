from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnabledBaselineParameterSummary(SdkBaseModel):
    key: str
    """A string denoting the parameter key."""

    value: dict[str, Any]
    """A low-level document object of any type (for example, a Java Object)."""


class EnabledBaselineParameterSummaryDict(TypedDict):
    key: str
    value: dict[str, Any]
