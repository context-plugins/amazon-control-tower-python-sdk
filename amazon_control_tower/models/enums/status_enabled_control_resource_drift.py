from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnabledControlResourceDrift(str, Enum):
    """The status of resource drift for the enabled control, indicating whether the underlying resources match the
    expected configuration."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StatusEnabledControlResourceDriftOrStr: TypeAlias = Annotated[
    StatusEnabledControlResourceDrift | str, open_enum_validator(StatusEnabledControlResourceDrift)
]
