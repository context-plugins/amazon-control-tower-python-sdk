from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsControlTowerControlsApi(str, Enum):
    """One of IN_PROGRESS, SUCEEDED, or FAILED."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusAwsControlTowerControlsApiOrStr: TypeAlias = Annotated[
    StatusAwsControlTowerControlsApi | str, open_enum_validator(StatusAwsControlTowerControlsApi)
]
