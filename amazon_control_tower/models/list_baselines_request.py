from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBaselinesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to be shown."""


class ListBaselinesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
