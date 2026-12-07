from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusControlOperationFilter(str, Enum):
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusControlOperationFilterOrStr: TypeAlias = Annotated[
    StatusControlOperationFilter | str, open_enum_validator(StatusControlOperationFilter)
]
