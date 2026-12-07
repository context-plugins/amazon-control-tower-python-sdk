from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsControlTowerLandingZonesApi(str, Enum):
    """Valid values: SUCCEEDED: The landing zone operation succeeded. IN_PROGRESS: The landing zone operation is in
    progress. FAILED: The landing zone operation failed."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusAwsControlTowerLandingZonesApiOrStr: TypeAlias = Annotated[
    StatusAwsControlTowerLandingZonesApi | str, open_enum_validator(StatusAwsControlTowerLandingZonesApi)
]
