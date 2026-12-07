from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnabledControlParameterSummary(SdkBaseModel):
    key: str
    """The key of a key/value pair."""

    value: dict[str, Any]
    """The value of a key/value pair."""


class EnabledControlParameterSummaryDict(TypedDict):
    key: str
    value: dict[str, Any]
