from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Region(SdkBaseModel):
    name: Optional[str] = UNSET
    """The Amazon Web Services Region name."""


class RegionDict(TypedDict):
    name: NotRequired[str]
