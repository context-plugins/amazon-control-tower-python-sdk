from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: dict[str, str]
    """A list of tags, as key:value strings."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: dict[str, str]
