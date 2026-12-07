from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_enabled_baseline_inheritance_drift import StatusEnabledBaselineInheritanceDriftOrStr


class EnabledBaselineInheritanceDrift(SdkBaseModel):
    status: Optional[StatusEnabledBaselineInheritanceDriftOrStr] = UNSET
    """The inheritance drift status for enabled baselines."""


class EnabledBaselineInheritanceDriftDict(TypedDict):
    status: NotRequired[StatusEnabledBaselineInheritanceDriftOrStr]
