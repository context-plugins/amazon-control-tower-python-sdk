from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_enabled_control_resource_drift import StatusEnabledControlResourceDriftOrStr


class EnabledControlResourceDrift(SdkBaseModel):
    status: Optional[StatusEnabledControlResourceDriftOrStr] = UNSET
    """The status of resource drift for the enabled control, indicating whether the underlying resources match the
    expected configuration."""


class EnabledControlResourceDriftDict(TypedDict):
    status: NotRequired[StatusEnabledControlResourceDriftOrStr]
