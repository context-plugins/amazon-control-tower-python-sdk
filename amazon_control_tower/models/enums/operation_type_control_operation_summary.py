from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeControlOperationSummary(str, Enum):
    """The type of operation."""

    ENABLE_CONTROL = "ENABLE_CONTROL"
    DISABLE_CONTROL = "DISABLE_CONTROL"
    UPDATE_ENABLED_CONTROL = "UPDATE_ENABLED_CONTROL"
    RESET_ENABLED_CONTROL = "RESET_ENABLED_CONTROL"

    __str__ = str.__str__


OperationTypeControlOperationSummaryOrStr: TypeAlias = Annotated[
    OperationTypeControlOperationSummary | str, open_enum_validator(OperationTypeControlOperationSummary)
]
