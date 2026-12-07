from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enabled_control_inheritance_drift import EnabledControlInheritanceDrift, EnabledControlInheritanceDriftDict
from .enabled_control_resource_drift import EnabledControlResourceDrift, EnabledControlResourceDriftDict


class EnabledControlDriftTypes(SdkBaseModel):
    inheritance: Optional[EnabledControlInheritanceDrift] = UNSET
    resource: Optional[EnabledControlResourceDrift] = UNSET


class EnabledControlDriftTypesDict(TypedDict):
    inheritance: NotRequired[EnabledControlInheritanceDriftDict]
    resource: NotRequired[EnabledControlResourceDriftDict]
