from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnabledControlInheritanceDrift(str, Enum):
    """The status of inheritance drift for the enabled control, indicating whether inheritance configuration matches
    expectations."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StatusEnabledControlInheritanceDriftOrStr: TypeAlias = Annotated[
    StatusEnabledControlInheritanceDrift | str, open_enum_validator(StatusEnabledControlInheritanceDrift)
]
