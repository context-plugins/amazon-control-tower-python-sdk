from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InheritanceDriftStatusAwsControlTowerControlsApi(str, Enum):
    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


InheritanceDriftStatusAwsControlTowerControlsApiOrStr: TypeAlias = Annotated[
    InheritanceDriftStatusAwsControlTowerControlsApi | str,
    open_enum_validator(InheritanceDriftStatusAwsControlTowerControlsApi),
]
