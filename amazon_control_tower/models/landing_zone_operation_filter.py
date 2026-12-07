from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_landing_zone_operation_filter import StatusLandingZoneOperationFilterOrStr
from .enums.type import TypeOrStr


class LandingZoneOperationFilter(SdkBaseModel):
    types: Optional[list[TypeOrStr]] = UNSET
    """The set of landing zone operation types selected by the filter."""

    statuses: Optional[list[StatusLandingZoneOperationFilterOrStr]] = UNSET
    """The statuses of the set of landing zone operations selected by the filter."""


class LandingZoneOperationFilterDict(TypedDict):
    types: NotRequired[list[TypeOrStr]]
    statuses: NotRequired[list[StatusLandingZoneOperationFilterOrStr]]
