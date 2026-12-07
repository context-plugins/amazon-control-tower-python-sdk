from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemediationType(str, Enum):
    INHERITANCE_DRIFT = "INHERITANCE_DRIFT"

    __str__ = str.__str__


RemediationTypeOrStr: TypeAlias = Annotated[RemediationType | str, open_enum_validator(RemediationType)]
