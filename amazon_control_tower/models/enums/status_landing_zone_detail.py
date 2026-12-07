from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLandingZoneDetail(str, Enum):
    """The landing zone deployment status. One of ACTIVE, PROCESSING, FAILED."""

    ACTIVE = "ACTIVE"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusLandingZoneDetailOrStr: TypeAlias = Annotated[
    StatusLandingZoneDetail | str, open_enum_validator(StatusLandingZoneDetail)
]
