from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InheritanceDriftStatus(str, Enum):
    IN_SYNC = "IN_SYNC"
    DRIFTED = "DRIFTED"

    __str__ = str.__str__


InheritanceDriftStatusOrStr: TypeAlias = Annotated[
    InheritanceDriftStatus | str, open_enum_validator(InheritanceDriftStatus)
]
