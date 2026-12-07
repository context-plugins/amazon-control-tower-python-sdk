from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DriftStatus(str, Enum):
    """The drift status of the enabled control. Valid values: DRIFTED: The enabledControl deployed in this configuration
    doesn’t match the configuration that Amazon Web Services Control Tower expected. IN_SYNC: The enabledControl
    deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected.
    NOT_CHECKING: Amazon Web Services Control Tower does not check drift for this enabled control. Drift is not
    supported for the control type. UNKNOWN: Amazon Web Services Control Tower is not able to check the drift status for
    the enabled control."""

    DRIFTED = "DRIFTED"
    IN_SYNC = "IN_SYNC"
    NOT_CHECKING = "NOT_CHECKING"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


DriftStatusOrStr: TypeAlias = Annotated[DriftStatus | str, open_enum_validator(DriftStatus)]
