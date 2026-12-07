from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeAwsControlTowerControlsApi(str, Enum):
    """One of ENABLE_CONTROL or DISABLE_CONTROL."""

    ENABLE_CONTROL = "ENABLE_CONTROL"
    DISABLE_CONTROL = "DISABLE_CONTROL"
    UPDATE_ENABLED_CONTROL = "UPDATE_ENABLED_CONTROL"
    RESET_ENABLED_CONTROL = "RESET_ENABLED_CONTROL"

    __str__ = str.__str__


OperationTypeAwsControlTowerControlsApiOrStr: TypeAlias = Annotated[
    OperationTypeAwsControlTowerControlsApi | str, open_enum_validator(OperationTypeAwsControlTowerControlsApi)
]
