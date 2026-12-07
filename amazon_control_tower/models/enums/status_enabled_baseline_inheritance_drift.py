from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnabledBaselineInheritanceDrift(str, Enum):
    """The inheritance drift status for enabled baselines."""

    IN_SYNC = "IN_SYNC"
    DRIFTED = "DRIFTED"

    __str__ = str.__str__


StatusEnabledBaselineInheritanceDriftOrStr: TypeAlias = Annotated[
    StatusEnabledBaselineInheritanceDrift | str, open_enum_validator(StatusEnabledBaselineInheritanceDrift)
]
