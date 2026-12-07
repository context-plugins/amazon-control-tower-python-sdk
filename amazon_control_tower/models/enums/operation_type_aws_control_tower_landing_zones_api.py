from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeAwsControlTowerLandingZonesApi(str, Enum):
    """The landing zone operation type. Valid values: DELETE: The DeleteLandingZone operation. CREATE: The
    CreateLandingZone operation. UPDATE: The UpdateLandingZone operation. RESET: The ResetLandingZone operation."""

    DELETE = "DELETE"
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    RESET = "RESET"

    __str__ = str.__str__


OperationTypeAwsControlTowerLandingZonesApiOrStr: TypeAlias = Annotated[
    OperationTypeAwsControlTowerLandingZonesApi | str, open_enum_validator(OperationTypeAwsControlTowerLandingZonesApi)
]
