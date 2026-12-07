from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DriftStatusEnabledControlFilter(str, Enum):
    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


DriftStatusEnabledControlFilterOrStr: TypeAlias = Annotated[
    DriftStatusEnabledControlFilter | str, open_enum_validator(DriftStatusEnabledControlFilter)
]
