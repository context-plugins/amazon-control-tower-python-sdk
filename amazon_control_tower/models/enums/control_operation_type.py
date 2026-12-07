from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ControlOperationType(str, Enum):
    ENABLE_CONTROL = "ENABLE_CONTROL"
    DISABLE_CONTROL = "DISABLE_CONTROL"
    UPDATE_ENABLED_CONTROL = "UPDATE_ENABLED_CONTROL"
    RESET_ENABLED_CONTROL = "RESET_ENABLED_CONTROL"

    __str__ = str.__str__


ControlOperationTypeOrStr: TypeAlias = Annotated[ControlOperationType | str, open_enum_validator(ControlOperationType)]
