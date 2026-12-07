from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_control_drift_types import EnabledControlDriftTypes, EnabledControlDriftTypesDict
from .enums.drift_status import DriftStatusOrStr


class DriftStatusSummary(SdkBaseModel):
    drift_status: Optional[DriftStatusOrStr] = Field(default=UNSET, alias="driftStatus")
    """The drift status of the enabled control. Valid values: DRIFTED: The enabledControl deployed in this configuration
    doesn’t match the configuration that Amazon Web Services Control Tower expected. IN_SYNC: The enabledControl
    deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected.
    NOT_CHECKING: Amazon Web Services Control Tower does not check drift for this enabled control. Drift is not
    supported for the control type. UNKNOWN: Amazon Web Services Control Tower is not able to check the drift status for
    the enabled control."""

    types: Optional[EnabledControlDriftTypes] = UNSET


class DriftStatusSummaryDict(TypedDict):
    drift_status: NotRequired[DriftStatusOrStr]
    types: NotRequired[EnabledControlDriftTypesDict]
