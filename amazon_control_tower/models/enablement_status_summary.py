from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_enablement_status_summary import StatusEnablementStatusSummaryOrStr


class EnablementStatusSummary(SdkBaseModel):
    status: Optional[StatusEnablementStatusSummaryOrStr] = UNSET
    """The deployment status of the enabled resource. Valid values: SUCCEEDED: The EnabledControl or EnabledBaseline
    configuration was deployed successfully. UNDER_CHANGE: The EnabledControl or EnabledBaseline configuration is
    changing. FAILED: The EnabledControl or EnabledBaseline configuration failed to deploy."""

    last_operation_identifier: Optional[str] = Field(default=UNSET, alias="lastOperationIdentifier")
    """The last operation identifier for the enabled resource."""


class EnablementStatusSummaryDict(TypedDict):
    status: NotRequired[StatusEnablementStatusSummaryOrStr]
    last_operation_identifier: NotRequired[str]
