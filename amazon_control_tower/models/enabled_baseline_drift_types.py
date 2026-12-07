from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_baseline_inheritance_drift import EnabledBaselineInheritanceDrift, EnabledBaselineInheritanceDriftDict


class EnabledBaselineDriftTypes(SdkBaseModel):
    inheritance: Optional[EnabledBaselineInheritanceDrift] = UNSET


class EnabledBaselineDriftTypesDict(TypedDict):
    inheritance: NotRequired[EnabledBaselineInheritanceDriftDict]
