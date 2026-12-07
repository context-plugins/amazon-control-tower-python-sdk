from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLandingZoneOperationSummary(str, Enum):
    """The status of the landing zone operation."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusLandingZoneOperationSummaryOrStr: TypeAlias = Annotated[
    StatusLandingZoneOperationSummary | str, open_enum_validator(StatusLandingZoneOperationSummary)
]
