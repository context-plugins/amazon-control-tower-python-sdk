from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusControlOperationSummary(str, Enum):
    """The status of the specified control operation."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusControlOperationSummaryOrStr: TypeAlias = Annotated[
    StatusControlOperationSummary | str, open_enum_validator(StatusControlOperationSummary)
]
