from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.inheritance_drift_status import InheritanceDriftStatusOrStr
from .enums.status_enabled_baseline_filter import StatusEnabledBaselineFilterOrStr


class EnabledBaselineFilter(SdkBaseModel):
    target_identifiers: Optional[list[str]] = Field(default=UNSET, alias="targetIdentifiers")
    """Identifiers for the targets of the Baseline filter operation."""

    baseline_identifiers: Optional[list[str]] = Field(default=UNSET, alias="baselineIdentifiers")
    """Identifiers for the Baseline objects returned as part of the filter operation."""

    parent_identifiers: Optional[list[str]] = Field(default=UNSET, alias="parentIdentifiers")
    """An optional filter that sets up a list of parentIdentifiers to filter the results of the ListEnabledBaseline
    output."""

    statuses: Optional[list[StatusEnabledBaselineFilterOrStr]] = UNSET
    """A list of EnablementStatus items."""

    inheritance_drift_statuses: Optional[list[InheritanceDriftStatusOrStr]] = Field(
        default=UNSET, alias="inheritanceDriftStatuses"
    )
    """A list of EnabledBaselineDriftStatus items for enabled baselines."""


class EnabledBaselineFilterDict(TypedDict):
    target_identifiers: NotRequired[list[str]]
    baseline_identifiers: NotRequired[list[str]]
    parent_identifiers: NotRequired[list[str]]
    statuses: NotRequired[list[StatusEnabledBaselineFilterOrStr]]
    inheritance_drift_statuses: NotRequired[list[InheritanceDriftStatusOrStr]]
