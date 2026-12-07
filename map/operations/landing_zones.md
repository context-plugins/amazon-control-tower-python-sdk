<!-- Generated file — do not edit; regenerated with the SDK. -->

# LandingZones — operations

Accessor: `client.landing_zones` · Source: `amazon_control_tower/apis/landing_zones.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.landing_zones.create_landing_zone

- **Route**: `POST /create-landingzone`
- **Auth**: `sigv4`
- **Signature**: `def create_landing_zone(*, body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLandingZoneOutput`
- **Returns (raw)**: `ApiResult[CreateLandingZoneOutput, CreateLandingZoneErrorBody]`
- **Error**: `CreateLandingZoneErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateLandingzoneRequest` | `amazon_control_tower/models/create_landingzone_request.py` |
| `CreateLandingzoneRequestDict` | `amazon_control_tower/models/create_landingzone_request.py` |
| `CreateLandingZoneOutput` | `amazon_control_tower/models/create_landing_zone_output.py` |
| `CreateLandingZoneErrorBody` | `amazon_control_tower/errors/create_landing_zone_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.delete_landing_zone

- **Route**: `POST /delete-landingzone`
- **Auth**: `sigv4`
- **Signature**: `def delete_landing_zone(*, body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteLandingZoneOutput`
- **Returns (raw)**: `ApiResult[DeleteLandingZoneOutput, DeleteLandingZoneErrorBody]`
- **Error**: `DeleteLandingZoneErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLandingzoneRequest` | `amazon_control_tower/models/delete_landingzone_request.py` |
| `DeleteLandingzoneRequestDict` | `amazon_control_tower/models/delete_landingzone_request.py` |
| `DeleteLandingZoneOutput` | `amazon_control_tower/models/delete_landing_zone_output.py` |
| `DeleteLandingZoneErrorBody` | `amazon_control_tower/errors/delete_landing_zone_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.get_landing_zone

- **Route**: `POST /get-landingzone`
- **Auth**: `sigv4`
- **Signature**: `def get_landing_zone(*, body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetLandingZoneOutput`
- **Returns (raw)**: `ApiResult[GetLandingZoneOutput, GetLandingZoneErrorBody]`
- **Error**: `GetLandingZoneErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLandingzoneRequest` | `amazon_control_tower/models/get_landingzone_request.py` |
| `GetLandingzoneRequestDict` | `amazon_control_tower/models/get_landingzone_request.py` |
| `GetLandingZoneOutput` | `amazon_control_tower/models/get_landing_zone_output.py` |
| `GetLandingZoneErrorBody` | `amazon_control_tower/errors/get_landing_zone_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.get_landing_zone_operation

- **Route**: `POST /get-landingzone-operation`
- **Auth**: `sigv4`
- **Signature**: `def get_landing_zone_operation(*, body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetLandingZoneOperationOutput`
- **Returns (raw)**: `ApiResult[GetLandingZoneOperationOutput, GetLandingZoneOperationErrorBody]`
- **Error**: `GetLandingZoneOperationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLandingzoneOperationRequest` | `amazon_control_tower/models/get_landingzone_operation_request.py` |
| `GetLandingzoneOperationRequestDict` | `amazon_control_tower/models/get_landingzone_operation_request.py` |
| `GetLandingZoneOperationOutput` | `amazon_control_tower/models/get_landing_zone_operation_output.py` |
| `GetLandingZoneOperationErrorBody` | `amazon_control_tower/errors/get_landing_zone_operation_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.list_landing_zone_operations

- **Route**: `POST /list-landingzone-operations`
- **Auth**: `sigv4`
- **Signature**: `def list_landing_zone_operations(*, body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLandingZoneOperationsOutput`
- **Returns (raw)**: `ApiResult[ListLandingZoneOperationsOutput, ListLandingZoneOperationsErrorBody]`
- **Error**: `ListLandingZoneOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLandingzoneOperationsRequest` | `amazon_control_tower/models/list_landingzone_operations_request.py` |
| `ListLandingzoneOperationsRequestDict` | `amazon_control_tower/models/list_landingzone_operations_request.py` |
| `ListLandingZoneOperationsOutput` | `amazon_control_tower/models/list_landing_zone_operations_output.py` |
| `ListLandingZoneOperationsErrorBody` | `amazon_control_tower/errors/list_landing_zone_operations_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.list_landing_zones

- **Route**: `POST /list-landingzones`
- **Auth**: `sigv4`
- **Signature**: `def list_landing_zones(*, body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLandingZonesOutput`
- **Returns (raw)**: `ApiResult[ListLandingZonesOutput, ListLandingZonesErrorBody]`
- **Error**: `ListLandingZonesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLandingzonesRequest` | `amazon_control_tower/models/list_landingzones_request.py` |
| `ListLandingzonesRequestDict` | `amazon_control_tower/models/list_landingzones_request.py` |
| `ListLandingZonesOutput` | `amazon_control_tower/models/list_landing_zones_output.py` |
| `ListLandingZonesErrorBody` | `amazon_control_tower/errors/list_landing_zones_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.reset_landing_zone

- **Route**: `POST /reset-landingzone`
- **Auth**: `sigv4`
- **Signature**: `def reset_landing_zone(*, body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResetLandingZoneOutput`
- **Returns (raw)**: `ApiResult[ResetLandingZoneOutput, ResetLandingZoneErrorBody]`
- **Error**: `ResetLandingZoneErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetLandingzoneRequest` | `amazon_control_tower/models/reset_landingzone_request.py` |
| `ResetLandingzoneRequestDict` | `amazon_control_tower/models/reset_landingzone_request.py` |
| `ResetLandingZoneOutput` | `amazon_control_tower/models/reset_landing_zone_output.py` |
| `ResetLandingZoneErrorBody` | `amazon_control_tower/errors/reset_landing_zone_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

### client.landing_zones.update_landing_zone

- **Route**: `POST /update-landingzone`
- **Auth**: `sigv4`
- **Signature**: `def update_landing_zone(*, body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateLandingZoneOutput`
- **Returns (raw)**: `ApiResult[UpdateLandingZoneOutput, UpdateLandingZoneErrorBody]`
- **Error**: `UpdateLandingZoneErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLandingzoneRequest` | `amazon_control_tower/models/update_landingzone_request.py` |
| `UpdateLandingzoneRequestDict` | `amazon_control_tower/models/update_landingzone_request.py` |
| `UpdateLandingZoneOutput` | `amazon_control_tower/models/update_landing_zone_output.py` |
| `UpdateLandingZoneErrorBody` | `amazon_control_tower/errors/update_landing_zone_error.py` |
| `ValidationException` | `amazon_control_tower/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_control_tower/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_control_tower/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_control_tower/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_control_tower/models/throttling_exception.py` |
| `InternalServerException` | `amazon_control_tower/models/internal_server_exception.py` |

