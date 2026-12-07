from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationType(str, Enum):
    """An enumerated type (enum) with possible values of ENABLE_BASELINE, DISABLE_BASELINE, UPDATE_ENABLED_BASELINE, or
    RESET_ENABLED_BASELINE."""

    ENABLE_BASELINE = "ENABLE_BASELINE"
    DISABLE_BASELINE = "DISABLE_BASELINE"
    UPDATE_ENABLED_BASELINE = "UPDATE_ENABLED_BASELINE"
    RESET_ENABLED_BASELINE = "RESET_ENABLED_BASELINE"

    __str__ = str.__str__


OperationTypeOrStr: TypeAlias = Annotated[OperationType | str, open_enum_validator(OperationType)]
