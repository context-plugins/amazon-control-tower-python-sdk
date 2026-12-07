<!-- Generated file — do not edit; regenerated with the SDK. -->

# Controls — operations

Accessor: `client.controls` · Source: `amazon_control_tower/apis/controls.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.controls.disable_control

- **Route**: `POST /disable-control`
- **Auth**: `sigv4`
- **Signature**: `def disable_control(*, body: DisableControlRequest | DisableControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisableControlOutput`
- **Returns (raw)**: `ApiResult[DisableControlOutput, DisableControlErrorBody]`
- **Error**: `DisableControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableControlRequest` | `amazon_control_tower/models/disable_control_request.py` |
| `DisableControlRequestDict` | `amazon_control_tower/models/disable_control_request.py` |
| `DisableControlOutput` | `amazon_control_tower/models/disable_control_output.py` |
| `DisableControlErrorBody` | `amazon_control_tower/errors/disable_control_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.enable_control

- **Route**: `POST /enable-control`
- **Auth**: `sigv4`
- **Signature**: `def enable_control(*, body: EnableControlRequest | EnableControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EnableControlOutput`
- **Returns (raw)**: `ApiResult[EnableControlOutput, EnableControlErrorBody]`
- **Error**: `EnableControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnableControlRequest` | `amazon_control_tower/models/enable_control_request.py` |
| `EnableControlRequestDict` | `amazon_control_tower/models/enable_control_request.py` |
| `EnableControlOutput` | `amazon_control_tower/models/enable_control_output.py` |
| `EnableControlErrorBody` | `amazon_control_tower/errors/enable_control_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.get_control_operation

- **Route**: `POST /get-control-operation`
- **Auth**: `sigv4`
- **Signature**: `def get_control_operation(*, body: DisableControlOutput | DisableControlOutputDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetControlOperationOutput`
- **Returns (raw)**: `ApiResult[GetControlOperationOutput, GetControlOperationErrorBody]`
- **Error**: `GetControlOperationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableControlOutput` | `amazon_control_tower/models/disable_control_output.py` |
| `DisableControlOutputDict` | `amazon_control_tower/models/disable_control_output.py` |
| `GetControlOperationOutput` | `amazon_control_tower/models/get_control_operation_output.py` |
| `GetControlOperationErrorBody` | `amazon_control_tower/errors/get_control_operation_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.get_enabled_control

- **Route**: `POST /get-enabled-control`
- **Auth**: `sigv4`
- **Signature**: `def get_enabled_control(*, body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetEnabledControlOutput`
- **Returns (raw)**: `ApiResult[GetEnabledControlOutput, GetEnabledControlErrorBody]`
- **Error**: `GetEnabledControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnabledControlRequest` | `amazon_control_tower/models/get_enabled_control_request.py` |
| `GetEnabledControlRequestDict` | `amazon_control_tower/models/get_enabled_control_request.py` |
| `GetEnabledControlOutput` | `amazon_control_tower/models/get_enabled_control_output.py` |
| `GetEnabledControlErrorBody` | `amazon_control_tower/errors/get_enabled_control_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.list_control_operations

- **Route**: `POST /list-control-operations`
- **Auth**: `sigv4`
- **Signature**: `def list_control_operations(*, body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListControlOperationsOutput`
- **Returns (raw)**: `ApiResult[ListControlOperationsOutput, ListControlOperationsErrorBody]`
- **Error**: `ListControlOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListControlOperationsRequest` | `amazon_control_tower/models/list_control_operations_request.py` |
| `ListControlOperationsRequestDict` | `amazon_control_tower/models/list_control_operations_request.py` |
| `ListControlOperationsOutput` | `amazon_control_tower/models/list_control_operations_output.py` |
| `ListControlOperationsErrorBody` | `amazon_control_tower/errors/list_control_operations_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.list_enabled_controls

- **Route**: `POST /list-enabled-controls`
- **Auth**: `sigv4`
- **Signature**: `def list_enabled_controls(*, body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListEnabledControlsOutput`
- **Returns (raw)**: `ApiResult[ListEnabledControlsOutput, ListEnabledControlsErrorBody]`
- **Error**: `ListEnabledControlsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnabledControlsRequest` | `amazon_control_tower/models/list_enabled_controls_request.py` |
| `ListEnabledControlsRequestDict` | `amazon_control_tower/models/list_enabled_controls_request.py` |
| `ListEnabledControlsOutput` | `amazon_control_tower/models/list_enabled_controls_output.py` |
| `ListEnabledControlsErrorBody` | `amazon_control_tower/errors/list_enabled_controls_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.reset_enabled_control

- **Route**: `POST /reset-enabled-control`
- **Auth**: `sigv4`
- **Signature**: `def reset_enabled_control(*, body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResetEnabledControlOutput`
- **Returns (raw)**: `ApiResult[ResetEnabledControlOutput, ResetEnabledControlErrorBody]`
- **Error**: `ResetEnabledControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetEnabledControlRequest` | `amazon_control_tower/models/reset_enabled_control_request.py` |
| `ResetEnabledControlRequestDict` | `amazon_control_tower/models/reset_enabled_control_request.py` |
| `ResetEnabledControlOutput` | `amazon_control_tower/models/reset_enabled_control_output.py` |
| `ResetEnabledControlErrorBody` | `amazon_control_tower/errors/reset_enabled_control_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.controls.update_enabled_control

- **Route**: `POST /update-enabled-control`
- **Auth**: `sigv4`
- **Signature**: `def update_enabled_control(*, body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateEnabledControlOutput`
- **Returns (raw)**: `ApiResult[UpdateEnabledControlOutput, UpdateEnabledControlErrorBody]`
- **Error**: `UpdateEnabledControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateEnabledControlRequest` | `amazon_control_tower/models/update_enabled_control_request.py` |
| `UpdateEnabledControlRequestDict` | `amazon_control_tower/models/update_enabled_control_request.py` |
| `UpdateEnabledControlOutput` | `amazon_control_tower/models/update_enabled_control_output.py` |
| `UpdateEnabledControlErrorBody` | `amazon_control_tower/errors/update_enabled_control_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_control_tower/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

