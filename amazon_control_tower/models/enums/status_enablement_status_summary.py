from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnablementStatusSummary(str, Enum):
    """The deployment status of the enabled resource. Valid values: SUCCEEDED: The EnabledControl or EnabledBaseline
    configuration was deployed successfully. UNDER_CHANGE: The EnabledControl or EnabledBaseline configuration is
    changing. FAILED: The EnabledControl or EnabledBaseline configuration failed to deploy."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    UNDER_CHANGE = "UNDER_CHANGE"

    __str__ = str.__str__


StatusEnablementStatusSummaryOrStr: TypeAlias = Annotated[
    StatusEnablementStatusSummary | str, open_enum_validator(StatusEnablementStatusSummary)
]
