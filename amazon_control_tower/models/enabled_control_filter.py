from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.drift_status_enabled_control_filter import DriftStatusEnabledControlFilterOrStr
from .enums.inheritance_drift_status_aws_control_tower_controls_api import (
    InheritanceDriftStatusAwsControlTowerControlsApiOrStr,
)
from .enums.resource_drift_status import ResourceDriftStatusOrStr
from .enums.status_enabled_control_filter import StatusEnabledControlFilterOrStr


class EnabledControlFilter(SdkBaseModel):
    control_identifiers: Optional[list[str]] = Field(default=UNSET, alias="controlIdentifiers")
    """The set of controlIdentifier returned by the filter."""

    statuses: Optional[list[StatusEnabledControlFilterOrStr]] = UNSET
    """A list of EnablementStatus items."""

    drift_statuses: Optional[list[DriftStatusEnabledControlFilterOrStr]] = Field(default=UNSET, alias="driftStatuses")
    """A list of DriftStatus items."""

    parent_identifiers: Optional[list[str]] = Field(default=UNSET, alias="parentIdentifiers")
    """Filters enabled controls by their parent control identifiers, allowing you to find child controls of specific
    parent controls."""

    inheritance_drift_statuses: Optional[list[InheritanceDriftStatusAwsControlTowerControlsApiOrStr]] = Field(
        default=UNSET, alias="inheritanceDriftStatuses"
    )
    """Filters enabled controls by their inheritance drift status, allowing you to find controls with specific
    inheritance-related drift conditions."""

    resource_drift_statuses: Optional[list[ResourceDriftStatusOrStr]] = Field(
        default=UNSET, alias="resourceDriftStatuses"
    )
    """Filters enabled controls by their resource drift status, allowing you to find controls with specific
    resource-related drift conditions."""


class EnabledControlFilterDict(TypedDict):
    control_identifiers: NotRequired[list[str]]
    statuses: NotRequired[list[StatusEnabledControlFilterOrStr]]
    drift_statuses: NotRequired[list[DriftStatusEnabledControlFilterOrStr]]
    parent_identifiers: NotRequired[list[str]]
    inheritance_drift_statuses: NotRequired[list[InheritanceDriftStatusAwsControlTowerControlsApiOrStr]]
    resource_drift_statuses: NotRequired[list[ResourceDriftStatusOrStr]]
