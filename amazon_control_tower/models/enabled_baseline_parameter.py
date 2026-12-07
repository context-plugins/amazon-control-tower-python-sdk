from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnabledBaselineParameter(SdkBaseModel):
    key: str
    """A string denoting the parameter key."""

    value: dict[str, Any]
    """A low-level Document object of any type (for example, a Java Object)."""


class EnabledBaselineParameterDict(TypedDict):
    key: str
    value: dict[str, Any]
