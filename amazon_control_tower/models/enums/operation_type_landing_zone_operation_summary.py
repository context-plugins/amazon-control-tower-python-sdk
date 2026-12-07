from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeLandingZoneOperationSummary(str, Enum):
    """The type of the landing zone operation."""

    DELETE = "DELETE"
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    RESET = "RESET"

    __str__ = str.__str__


OperationTypeLandingZoneOperationSummaryOrStr: TypeAlias = Annotated[
    OperationTypeLandingZoneOperationSummary | str, open_enum_validator(OperationTypeLandingZoneOperationSummary)
]
