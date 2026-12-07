from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLandingZoneDriftStatusSummary(str, Enum):
    """The drift status of the landing zone. Valid values: DRIFTED: The landing zone deployed in this configuration does
    not match the configuration that Amazon Web Services Control Tower expected. IN_SYNC: The landing zone deployed in
    this configuration matches the configuration that Amazon Web Services Control Tower expected."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"

    __str__ = str.__str__


StatusLandingZoneDriftStatusSummaryOrStr: TypeAlias = Annotated[
    StatusLandingZoneDriftStatusSummary | str, open_enum_validator(StatusLandingZoneDriftStatusSummary)
]
