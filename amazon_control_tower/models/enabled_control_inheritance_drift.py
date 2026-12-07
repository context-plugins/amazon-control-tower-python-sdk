from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_enabled_control_inheritance_drift import StatusEnabledControlInheritanceDriftOrStr


class EnabledControlInheritanceDrift(SdkBaseModel):
    status: Optional[StatusEnabledControlInheritanceDriftOrStr] = UNSET
    """The status of inheritance drift for the enabled control, indicating whether inheritance configuration matches
    expectations."""


class EnabledControlInheritanceDriftDict(TypedDict):
    status: NotRequired[StatusEnabledControlInheritanceDriftOrStr]
