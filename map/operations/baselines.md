<!-- Generated file — do not edit; regenerated with the SDK. -->

# Baselines — operations

Accessor: `client.baselines` · Source: `amazon_control_tower/apis/baselines.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.baselines.disable_baseline

- **Route**: `POST /disable-baseline`
- **Auth**: `sigv4`
- **Signature**: `def disable_baseline(*, body: DisableBaselineRequest | DisableBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisableBaselineOutput`
- **Returns (raw)**: `ApiResult[DisableBaselineOutput, DisableBaselineErrorBody]`
- **Error**: `DisableBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableBaselineRequest` | `amazon_control_tower/models/disable_baseline_request.py` |
| `DisableBaselineRequestDict` | `amazon_control_tower/models/disable_baseline_request.py` |
| `DisableBaselineOutput` | `amazon_control_tower/models/disable_baseline_output.py` |
| `DisableBaselineErrorBody` | `amazon_control_tower/errors/disable_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.enable_baseline

- **Route**: `POST /enable-baseline`
- **Auth**: `sigv4`
- **Signature**: `def enable_baseline(*, body: EnableBaselineRequest | EnableBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EnableBaselineOutput`
- **Returns (raw)**: `ApiResult[EnableBaselineOutput, EnableBaselineErrorBody]`
- **Error**: `EnableBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnableBaselineRequest` | `amazon_control_tower/models/enable_baseline_request.py` |
| `EnableBaselineRequestDict` | `amazon_control_tower/models/enable_baseline_request.py` |
| `EnableBaselineOutput` | `amazon_control_tower/models/enable_baseline_output.py` |
| `EnableBaselineErrorBody` | `amazon_control_tower/errors/enable_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.get_baseline

- **Route**: `POST /get-baseline`
- **Auth**: `sigv4`
- **Signature**: `def get_baseline(*, body: GetBaselineRequest | GetBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBaselineOutput`
- **Returns (raw)**: `ApiResult[GetBaselineOutput, GetBaselineErrorBody]`
- **Error**: `GetBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBaselineRequest` | `amazon_control_tower/models/get_baseline_request.py` |
| `GetBaselineRequestDict` | `amazon_control_tower/models/get_baseline_request.py` |
| `GetBaselineOutput` | `amazon_control_tower/models/get_baseline_output.py` |
| `GetBaselineErrorBody` | `amazon_control_tower/errors/get_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.get_baseline_operation

- **Route**: `POST /get-baseline-operation`
- **Auth**: `sigv4`
- **Signature**: `def get_baseline_operation(*, body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBaselineOperationOutput`
- **Returns (raw)**: `ApiResult[GetBaselineOperationOutput, GetBaselineOperationErrorBody]`
- **Error**: `GetBaselineOperationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBaselineOperationRequest` | `amazon_control_tower/models/get_baseline_operation_request.py` |
| `GetBaselineOperationRequestDict` | `amazon_control_tower/models/get_baseline_operation_request.py` |
| `GetBaselineOperationOutput` | `amazon_control_tower/models/get_baseline_operation_output.py` |
| `GetBaselineOperationErrorBody` | `amazon_control_tower/errors/get_baseline_operation_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.get_enabled_baseline

- **Route**: `POST /get-enabled-baseline`
- **Auth**: `sigv4`
- **Signature**: `def get_enabled_baseline(*, body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetEnabledBaselineOutput`
- **Returns (raw)**: `ApiResult[GetEnabledBaselineOutput, GetEnabledBaselineErrorBody]`
- **Error**: `GetEnabledBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnabledBaselineRequest` | `amazon_control_tower/models/get_enabled_baseline_request.py` |
| `GetEnabledBaselineRequestDict` | `amazon_control_tower/models/get_enabled_baseline_request.py` |
| `GetEnabledBaselineOutput` | `amazon_control_tower/models/get_enabled_baseline_output.py` |
| `GetEnabledBaselineErrorBody` | `amazon_control_tower/errors/get_enabled_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.list_baselines

- **Route**: `POST /list-baselines`
- **Auth**: `sigv4`
- **Signature**: `def list_baselines(*, body: ListBaselinesRequest | ListBaselinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListBaselinesOutput`
- **Returns (raw)**: `ApiResult[ListBaselinesOutput, ListBaselinesErrorBody]`
- **Error**: `ListBaselinesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBaselinesRequest` | `amazon_control_tower/models/list_baselines_request.py` |
| `ListBaselinesRequestDict` | `amazon_control_tower/models/list_baselines_request.py` |
| `ListBaselinesOutput` | `amazon_control_tower/models/list_baselines_output.py` |
| `ListBaselinesErrorBody` | `amazon_control_tower/errors/list_baselines_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.list_enabled_baselines

- **Route**: `POST /list-enabled-baselines`
- **Auth**: `sigv4`
- **Signature**: `def list_enabled_baselines(*, body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListEnabledBaselinesOutput`
- **Returns (raw)**: `ApiResult[ListEnabledBaselinesOutput, ListEnabledBaselinesErrorBody]`
- **Error**: `ListEnabledBaselinesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnabledBaselinesRequest` | `amazon_control_tower/models/list_enabled_baselines_request.py` |
| `ListEnabledBaselinesRequestDict` | `amazon_control_tower/models/list_enabled_baselines_request.py` |
| `ListEnabledBaselinesOutput` | `amazon_control_tower/models/list_enabled_baselines_output.py` |
| `ListEnabledBaselinesErrorBody` | `amazon_control_tower/errors/list_enabled_baselines_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.reset_enabled_baseline

- **Route**: `POST /reset-enabled-baseline`
- **Auth**: `sigv4`
- **Signature**: `def reset_enabled_baseline(*, body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResetEnabledBaselineOutput`
- **Returns (raw)**: `ApiResult[ResetEnabledBaselineOutput, ResetEnabledBaselineErrorBody]`
- **Error**: `ResetEnabledBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetEnabledBaselineRequest` | `amazon_control_tower/models/reset_enabled_baseline_request.py` |
| `ResetEnabledBaselineRequestDict` | `amazon_control_tower/models/reset_enabled_baseline_request.py` |
| `ResetEnabledBaselineOutput` | `amazon_control_tower/models/reset_enabled_baseline_output.py` |
| `ResetEnabledBaselineErrorBody` | `amazon_control_tower/errors/reset_enabled_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.baselines.update_enabled_baseline

- **Route**: `POST /update-enabled-baseline`
- **Auth**: `sigv4`
- **Signature**: `def update_enabled_baseline(*, body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateEnabledBaselineOutput`
- **Returns (raw)**: `ApiResult[UpdateEnabledBaselineOutput, UpdateEnabledBaselineErrorBody]`
- **Error**: `UpdateEnabledBaselineErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateEnabledBaselineRequest` | `amazon_control_tower/models/update_enabled_baseline_request.py` |
| `UpdateEnabledBaselineRequestDict` | `amazon_control_tower/models/update_enabled_baseline_request.py` |
| `UpdateEnabledBaselineOutput` | `amazon_control_tower/models/update_enabled_baseline_output.py` |
| `UpdateEnabledBaselineErrorBody` | `amazon_control_tower/errors/update_enabled_baseline_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

