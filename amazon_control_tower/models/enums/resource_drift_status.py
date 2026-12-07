from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceDriftStatus(str, Enum):
    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


ResourceDriftStatusOrStr: TypeAlias = Annotated[ResourceDriftStatus | str, open_enum_validator(ResourceDriftStatus)]
