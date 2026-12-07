from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLandingzonesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to continue the list from a previous API call with the same parameters."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of returned landing zone ARNs, which is one."""


class ListLandingzonesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
