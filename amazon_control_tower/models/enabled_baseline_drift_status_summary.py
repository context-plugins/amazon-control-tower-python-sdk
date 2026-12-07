from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_drift_types import EnabledBaselineDriftTypes, EnabledBaselineDriftTypesDict


class EnabledBaselineDriftStatusSummary(SdkBaseModel):
    types: Optional[EnabledBaselineDriftTypes] = UNSET


class EnabledBaselineDriftStatusSummaryDict(TypedDict):
    types: NotRequired[EnabledBaselineDriftTypesDict]
