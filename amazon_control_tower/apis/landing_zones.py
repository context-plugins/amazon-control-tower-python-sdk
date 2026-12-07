from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_landing_zone_error import CreateLandingZoneErrorBody, create_landing_zone_error_mapper
from ..errors.delete_landing_zone_error import DeleteLandingZoneErrorBody, delete_landing_zone_error_mapper
from ..errors.get_landing_zone_error import GetLandingZoneErrorBody, get_landing_zone_error_mapper
from ..errors.get_landing_zone_operation_error import (
    GetLandingZoneOperationErrorBody,
    get_landing_zone_operation_error_mapper,
)
from ..errors.list_landing_zone_operations_error import (
    ListLandingZoneOperationsErrorBody,
    list_landing_zone_operations_error_mapper,
)
from ..errors.list_landing_zones_error import ListLandingZonesErrorBody, list_landing_zones_error_mapper
from ..errors.reset_landing_zone_error import ResetLandingZoneErrorBody, reset_landing_zone_error_mapper
from ..errors.update_landing_zone_error import UpdateLandingZoneErrorBody, update_landing_zone_error_mapper
from ..models.create_landing_zone_output import CreateLandingZoneOutput
from ..models.create_landingzone_request import CreateLandingzoneRequest, CreateLandingzoneRequestDict
from ..models.delete_landing_zone_output import DeleteLandingZoneOutput
from ..models.delete_landingzone_request import DeleteLandingzoneRequest, DeleteLandingzoneRequestDict
from ..models.get_landing_zone_operation_output import GetLandingZoneOperationOutput
from ..models.get_landing_zone_output import GetLandingZoneOutput
from ..models.get_landingzone_operation_request import (
    GetLandingzoneOperationRequest,
    GetLandingzoneOperationRequestDict,
)
from ..models.get_landingzone_request import GetLandingzoneRequest, GetLandingzoneRequestDict
from ..models.list_landing_zone_operations_output import ListLandingZoneOperationsOutput
from ..models.list_landing_zones_output import ListLandingZonesOutput
from ..models.list_landingzone_operations_request import (
    ListLandingzoneOperationsRequest,
    ListLandingzoneOperationsRequestDict,
)
from ..models.list_landingzones_request import ListLandingzonesRequest, ListLandingzonesRequestDict
from ..models.reset_landing_zone_output import ResetLandingZoneOutput
from ..models.reset_landingzone_request import ResetLandingzoneRequest, ResetLandingzoneRequestDict
from ..models.update_landing_zone_output import UpdateLandingZoneOutput
from ..models.update_landingzone_request import UpdateLandingzoneRequest, UpdateLandingzoneRequestDict
from ..server.server import Server


class LandingZones:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LandingZonesWithRawResponse(client, server, auth)

    def create_landing_zone(
        self,
        *,
        body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLandingZoneOutput:
        """Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a
        landing zone, based on the parameters specified in the manifest JSON file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_landing_zone(body=body, request_options=request_options))

    def delete_landing_zone(
        self,
        *,
        body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteLandingZoneOutput:
        """Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services
        Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower. Decommissioning a
        landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you
        perform this decommissioning process only if you intend to stop using your landing zone.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_landing_zone(body=body, request_options=request_options))

    def get_landing_zone(
        self,
        *,
        body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLandingZoneOutput:
        """Returns details about the landing zone. Displays a message in case of error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_landing_zone(body=body, request_options=request_options))

    def get_landing_zone_operation(
        self,
        *,
        body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLandingZoneOperationOutput:
        """Returns the status of the specified landing zone operation. Details for an operation are available for 90
        days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_landing_zone_operation(body=body, request_options=request_options))

    def list_landing_zone_operations(
        self,
        *,
        body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLandingZoneOperationsOutput:
        """Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent
        operation first.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_landing_zone_operations(body=body, request_options=request_options))

    def list_landing_zones(
        self,
        *,
        body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLandingZonesOutput:
        """Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an
        ARN for existing accounts that do not yet have a landing zone ARN. Returns one landing zone ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_landing_zones(body=body, request_options=request_options))

    def reset_landing_zone(
        self,
        *,
        body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetLandingZoneOutput:
        """This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the
        parameters specified in the original configuration, which you specified in the manifest file. Nothing in the
        manifest file's original landing zone configuration is changed during the reset process, by default. This API is
        not the same as a rollback of a landing zone version, which is not a supported operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.reset_landing_zone(body=body, request_options=request_options))

    def update_landing_zone(
        self,
        *,
        body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateLandingZoneOutput:
        """This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone
        based on the new landing zone version, or on the changed parameters specified in the updated manifest file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_landing_zone(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LandingZonesWithRawResponse:
        return self._with_raw_response


class AsyncLandingZones:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLandingZonesWithRawResponse(client, server, auth)

    async def create_landing_zone(
        self,
        *,
        body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLandingZoneOutput:
        """Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a
        landing zone, based on the parameters specified in the manifest JSON file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_landing_zone(body=body, request_options=request_options))

    async def delete_landing_zone(
        self,
        *,
        body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteLandingZoneOutput:
        """Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services
        Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower. Decommissioning a
        landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you
        perform this decommissioning process only if you intend to stop using your landing zone.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_landing_zone(body=body, request_options=request_options))

    async def get_landing_zone(
        self,
        *,
        body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLandingZoneOutput:
        """Returns details about the landing zone. Displays a message in case of error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_landing_zone(body=body, request_options=request_options))

    async def get_landing_zone_operation(
        self,
        *,
        body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLandingZoneOperationOutput:
        """Returns the status of the specified landing zone operation. Details for an operation are available for 90
        days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_landing_zone_operation(body=body, request_options=request_options)
        )

    async def list_landing_zone_operations(
        self,
        *,
        body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLandingZoneOperationsOutput:
        """Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent
        operation first.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_landing_zone_operations(body=body, request_options=request_options)
        )

    async def list_landing_zones(
        self,
        *,
        body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLandingZonesOutput:
        """Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an
        ARN for existing accounts that do not yet have a landing zone ARN. Returns one landing zone ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_landing_zones(body=body, request_options=request_options))

    async def reset_landing_zone(
        self,
        *,
        body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetLandingZoneOutput:
        """This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the
        parameters specified in the original configuration, which you specified in the manifest file. Nothing in the
        manifest file's original landing zone configuration is changed during the reset process, by default. This API is
        not the same as a rollback of a landing zone version, which is not a supported operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.reset_landing_zone(body=body, request_options=request_options))

    async def update_landing_zone(
        self,
        *,
        body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateLandingZoneOutput:
        """This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone
        based on the new landing zone version, or on the changed parameters specified in the updated manifest file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_landing_zone(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLandingZonesWithRawResponse:
        return self._with_raw_response


class LandingZonesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_landing_zone(
        self,
        *,
        body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLandingZoneOutput, CreateLandingZoneErrorBody]:
        """Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a
        landing zone, based on the parameters specified in the manifest JSON file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLandingzoneRequest | CreateLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLandingZoneOutput],
            error_mapper=create_landing_zone_error_mapper,
            request_options=request_options,
        )

    def delete_landing_zone(
        self,
        *,
        body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteLandingZoneOutput, DeleteLandingZoneErrorBody]:
        """Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services
        Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower. Decommissioning a
        landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you
        perform this decommissioning process only if you intend to stop using your landing zone.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteLandingZoneOutput],
            error_mapper=delete_landing_zone_error_mapper,
            request_options=request_options,
        )

    def get_landing_zone(
        self,
        *,
        body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLandingZoneOutput, GetLandingZoneErrorBody]:
        """Returns details about the landing zone. Displays a message in case of error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLandingzoneRequest | GetLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLandingZoneOutput],
            error_mapper=get_landing_zone_error_mapper,
            request_options=request_options,
        )

    def get_landing_zone_operation(
        self,
        *,
        body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLandingZoneOperationOutput, GetLandingZoneOperationErrorBody]:
        """Returns the status of the specified landing zone operation. Details for an operation are available for 90
        days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-landingzone-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLandingZoneOperationOutput],
            error_mapper=get_landing_zone_operation_error_mapper,
            request_options=request_options,
        )

    def list_landing_zone_operations(
        self,
        *,
        body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLandingZoneOperationsOutput, ListLandingZoneOperationsErrorBody]:
        """Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent
        operation first.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-landingzone-operations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLandingZoneOperationsOutput],
            error_mapper=list_landing_zone_operations_error_mapper,
            request_options=request_options,
        )

    def list_landing_zones(
        self,
        *,
        body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLandingZonesOutput, ListLandingZonesErrorBody]:
        """Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an
        ARN for existing accounts that do not yet have a landing zone ARN. Returns one landing zone ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-landingzones"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLandingzonesRequest | ListLandingzonesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLandingZonesOutput],
            error_mapper=list_landing_zones_error_mapper,
            request_options=request_options,
        )

    def reset_landing_zone(
        self,
        *,
        body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetLandingZoneOutput, ResetLandingZoneErrorBody]:
        """This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the
        parameters specified in the original configuration, which you specified in the manifest file. Nothing in the
        manifest file's original landing zone configuration is changed during the reset process, by default. This API is
        not the same as a rollback of a landing zone version, which is not a supported operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetLandingzoneRequest | ResetLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetLandingZoneOutput],
            error_mapper=reset_landing_zone_error_mapper,
            request_options=request_options,
        )

    def update_landing_zone(
        self,
        *,
        body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLandingZoneOutput, UpdateLandingZoneErrorBody]:
        """This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone
        based on the new landing zone version, or on the changed parameters specified in the updated manifest file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateLandingZoneOutput],
            error_mapper=update_landing_zone_error_mapper,
            request_options=request_options,
        )


class AsyncLandingZonesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_landing_zone(
        self,
        *,
        body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLandingZoneOutput, CreateLandingZoneErrorBody]:
        """Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a
        landing zone, based on the parameters specified in the manifest JSON file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLandingzoneRequest | CreateLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLandingZoneOutput],
            error_mapper=create_landing_zone_error_mapper,
            request_options=request_options,
        )

    async def delete_landing_zone(
        self,
        *,
        body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteLandingZoneOutput, DeleteLandingZoneErrorBody]:
        """Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services
        Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower. Decommissioning a
        landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you
        perform this decommissioning process only if you intend to stop using your landing zone.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteLandingZoneOutput],
            error_mapper=delete_landing_zone_error_mapper,
            request_options=request_options,
        )

    async def get_landing_zone(
        self,
        *,
        body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLandingZoneOutput, GetLandingZoneErrorBody]:
        """Returns details about the landing zone. Displays a message in case of error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLandingzoneRequest | GetLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLandingZoneOutput],
            error_mapper=get_landing_zone_error_mapper,
            request_options=request_options,
        )

    async def get_landing_zone_operation(
        self,
        *,
        body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLandingZoneOperationOutput, GetLandingZoneOperationErrorBody]:
        """Returns the status of the specified landing zone operation. Details for an operation are available for 90
        days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-landingzone-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLandingZoneOperationOutput],
            error_mapper=get_landing_zone_operation_error_mapper,
            request_options=request_options,
        )

    async def list_landing_zone_operations(
        self,
        *,
        body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLandingZoneOperationsOutput, ListLandingZoneOperationsErrorBody]:
        """Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent
        operation first.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-landingzone-operations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLandingZoneOperationsOutput],
            error_mapper=list_landing_zone_operations_error_mapper,
            request_options=request_options,
        )

    async def list_landing_zones(
        self,
        *,
        body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLandingZonesOutput, ListLandingZonesErrorBody]:
        """Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an
        ARN for existing accounts that do not yet have a landing zone ARN. Returns one landing zone ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-landingzones"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLandingzonesRequest | ListLandingzonesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLandingZonesOutput],
            error_mapper=list_landing_zones_error_mapper,
            request_options=request_options,
        )

    async def reset_landing_zone(
        self,
        *,
        body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetLandingZoneOutput, ResetLandingZoneErrorBody]:
        """This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the
        parameters specified in the original configuration, which you specified in the manifest file. Nothing in the
        manifest file's original landing zone configuration is changed during the reset process, by default. This API is
        not the same as a rollback of a landing zone version, which is not a supported operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetLandingzoneRequest | ResetLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetLandingZoneOutput],
            error_mapper=reset_landing_zone_error_mapper,
            request_options=request_options,
        )

    async def update_landing_zone(
        self,
        *,
        body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLandingZoneOutput, UpdateLandingZoneErrorBody]:
        """This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone
        based on the new landing zone version, or on the changed parameters specified in the updated manifest file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-landingzone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateLandingZoneOutput],
            error_mapper=update_landing_zone_error_mapper,
            request_options=request_options,
        )
