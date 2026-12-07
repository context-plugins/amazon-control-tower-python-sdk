from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnabledBaselineFilter(str, Enum):
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    UNDER_CHANGE = "UNDER_CHANGE"

    __str__ = str.__str__


StatusEnabledBaselineFilterOrStr: TypeAlias = Annotated[
    StatusEnabledBaselineFilter | str, open_enum_validator(StatusEnabledBaselineFilter)
]
