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
from ..errors.disable_control_error import DisableControlErrorBody, disable_control_error_mapper
from ..errors.enable_control_error import EnableControlErrorBody, enable_control_error_mapper
from ..errors.get_control_operation_error import GetControlOperationErrorBody, get_control_operation_error_mapper
from ..errors.get_enabled_control_error import GetEnabledControlErrorBody, get_enabled_control_error_mapper
from ..errors.list_control_operations_error import ListControlOperationsErrorBody, list_control_operations_error_mapper
from ..errors.list_enabled_controls_error import ListEnabledControlsErrorBody, list_enabled_controls_error_mapper
from ..errors.reset_enabled_control_error import ResetEnabledControlErrorBody, reset_enabled_control_error_mapper
from ..errors.update_enabled_control_error import UpdateEnabledControlErrorBody, update_enabled_control_error_mapper
from ..models.disable_control_output import DisableControlOutput, DisableControlOutputDict
from ..models.disable_control_request import DisableControlRequest, DisableControlRequestDict
from ..models.enable_control_output import EnableControlOutput
from ..models.enable_control_request import EnableControlRequest, EnableControlRequestDict
from ..models.get_control_operation_output import GetControlOperationOutput
from ..models.get_enabled_control_output import GetEnabledControlOutput
from ..models.get_enabled_control_request import GetEnabledControlRequest, GetEnabledControlRequestDict
from ..models.list_control_operations_output import ListControlOperationsOutput
from ..models.list_control_operations_request import ListControlOperationsRequest, ListControlOperationsRequestDict
from ..models.list_enabled_controls_output import ListEnabledControlsOutput
from ..models.list_enabled_controls_request import ListEnabledControlsRequest, ListEnabledControlsRequestDict
from ..models.reset_enabled_control_output import ResetEnabledControlOutput
from ..models.reset_enabled_control_request import ResetEnabledControlRequest, ResetEnabledControlRequestDict
from ..models.update_enabled_control_output import UpdateEnabledControlOutput
from ..models.update_enabled_control_request import UpdateEnabledControlRequest, UpdateEnabledControlRequestDict
from ..server.server import Server


class Controls:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ControlsWithRawResponse(client, server, auth)

    def disable_control(
        self,
        *,
        body: DisableControlRequest | DisableControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisableControlOutput:
        """This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources will vary according
        to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.disable_control(body=body, request_options=request_options))

    def enable_control(
        self,
        *,
        body: EnableControlRequest | EnableControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EnableControlOutput:
        """This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources created will vary
        according to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.enable_control(body=body, request_options=request_options))

    def get_control_operation(
        self,
        *,
        body: DisableControlOutput | DisableControlOutputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetControlOperationOutput:
        """Returns the status of a particular EnableControl or DisableControl operation. Displays a message in case of
        error. Details for an operation are available for 90 days. For usage examples, see the Controls Reference Guide
        .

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
        return unwrap(self._with_raw_response.get_control_operation(body=body, request_options=request_options))

    def get_enabled_control(
        self,
        *,
        body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEnabledControlOutput:
        """Retrieves details about an enabled control. For usage examples, see the Controls Reference Guide .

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
        return unwrap(self._with_raw_response.get_enabled_control(body=body, request_options=request_options))

    def list_control_operations(
        self,
        *,
        body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListControlOperationsOutput:
        """Provides a list of operations in progress or queued. For usage examples, see ListControlOperation examples.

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
        return unwrap(self._with_raw_response.list_control_operations(body=body, request_options=request_options))

    def list_enabled_controls(
        self,
        *,
        body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnabledControlsOutput:
        """Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the
        accounts it contains. For usage examples, see the Controls Reference Guide .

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
        return unwrap(self._with_raw_response.list_enabled_controls(body=body, request_options=request_options))

    def reset_enabled_control(
        self,
        *,
        body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetEnabledControlOutput:
        """Resets an enabled control. Does not work for controls implemented with SCPs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.reset_enabled_control(body=body, request_options=request_options))

    def update_enabled_control(
        self,
        *,
        body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnabledControlOutput:
        """Updates the configuration of an already enabled control. If the enabled control shows an EnablementStatus of
        SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web
        Services Control Tower will not accept the request. If the enabled control shows an EnablementStatus of FAILED,
        Amazon Web Services Control Tower updates the control to match any valid parameters that you supply. If the
        DriftSummary status for the control shows as DRIFTED, you cannot call this API. Instead, you can update the
        control by calling the ResetEnabledControl API. Alternatively, you can call DisableControl and then call
        EnableControl again. Also, you can run an extending governance operation to repair drift. For usage examples,
        see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_enabled_control(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ControlsWithRawResponse:
        return self._with_raw_response


class AsyncControls:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncControlsWithRawResponse(client, server, auth)

    async def disable_control(
        self,
        *,
        body: DisableControlRequest | DisableControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisableControlOutput:
        """This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources will vary according
        to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.disable_control(body=body, request_options=request_options))

    async def enable_control(
        self,
        *,
        body: EnableControlRequest | EnableControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EnableControlOutput:
        """This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources created will vary
        according to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.enable_control(body=body, request_options=request_options))

    async def get_control_operation(
        self,
        *,
        body: DisableControlOutput | DisableControlOutputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetControlOperationOutput:
        """Returns the status of a particular EnableControl or DisableControl operation. Displays a message in case of
        error. Details for an operation are available for 90 days. For usage examples, see the Controls Reference Guide
        .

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
        return unwrap(await self._with_raw_response.get_control_operation(body=body, request_options=request_options))

    async def get_enabled_control(
        self,
        *,
        body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEnabledControlOutput:
        """Retrieves details about an enabled control. For usage examples, see the Controls Reference Guide .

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
        return unwrap(await self._with_raw_response.get_enabled_control(body=body, request_options=request_options))

    async def list_control_operations(
        self,
        *,
        body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListControlOperationsOutput:
        """Provides a list of operations in progress or queued. For usage examples, see ListControlOperation examples.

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
        return unwrap(await self._with_raw_response.list_control_operations(body=body, request_options=request_options))

    async def list_enabled_controls(
        self,
        *,
        body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnabledControlsOutput:
        """Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the
        accounts it contains. For usage examples, see the Controls Reference Guide .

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
        return unwrap(await self._with_raw_response.list_enabled_controls(body=body, request_options=request_options))

    async def reset_enabled_control(
        self,
        *,
        body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetEnabledControlOutput:
        """Resets an enabled control. Does not work for controls implemented with SCPs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.reset_enabled_control(body=body, request_options=request_options))

    async def update_enabled_control(
        self,
        *,
        body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnabledControlOutput:
        """Updates the configuration of an already enabled control. If the enabled control shows an EnablementStatus of
        SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web
        Services Control Tower will not accept the request. If the enabled control shows an EnablementStatus of FAILED,
        Amazon Web Services Control Tower updates the control to match any valid parameters that you supply. If the
        DriftSummary status for the control shows as DRIFTED, you cannot call this API. Instead, you can update the
        control by calling the ResetEnabledControl API. Alternatively, you can call DisableControl and then call
        EnableControl again. Also, you can run an extending governance operation to repair drift. For usage examples,
        see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_enabled_control(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncControlsWithRawResponse:
        return self._with_raw_response


class ControlsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_control(
        self,
        *,
        body: DisableControlRequest | DisableControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableControlOutput, DisableControlErrorBody]:
        """This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources will vary according
        to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableControlRequest | DisableControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisableControlOutput],
            error_mapper=disable_control_error_mapper,
            request_options=request_options,
        )

    def enable_control(
        self,
        *,
        body: EnableControlRequest | EnableControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableControlOutput, EnableControlErrorBody]:
        """This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources created will vary
        according to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableControlRequest | EnableControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EnableControlOutput],
            error_mapper=enable_control_error_mapper,
            request_options=request_options,
        )

    def get_control_operation(
        self,
        *,
        body: DisableControlOutput | DisableControlOutputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetControlOperationOutput, GetControlOperationErrorBody]:
        """Returns the status of a particular EnableControl or DisableControl operation. Displays a message in case of
        error. Details for an operation are available for 90 days. For usage examples, see the Controls Reference Guide
        .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-control-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableControlOutput | DisableControlOutputDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetControlOperationOutput],
            error_mapper=get_control_operation_error_mapper,
            request_options=request_options,
        )

    def get_enabled_control(
        self,
        *,
        body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnabledControlOutput, GetEnabledControlErrorBody]:
        """Retrieves details about an enabled control. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEnabledControlRequest | GetEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnabledControlOutput],
            error_mapper=get_enabled_control_error_mapper,
            request_options=request_options,
        )

    def list_control_operations(
        self,
        *,
        body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlOperationsOutput, ListControlOperationsErrorBody]:
        """Provides a list of operations in progress or queued. For usage examples, see ListControlOperation examples.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-control-operations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListControlOperationsRequest | ListControlOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListControlOperationsOutput],
            error_mapper=list_control_operations_error_mapper,
            request_options=request_options,
        )

    def list_enabled_controls(
        self,
        *,
        body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnabledControlsOutput, ListEnabledControlsErrorBody]:
        """Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the
        accounts it contains. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-enabled-controls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEnabledControlsRequest | ListEnabledControlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnabledControlsOutput],
            error_mapper=list_enabled_controls_error_mapper,
            request_options=request_options,
        )

    def reset_enabled_control(
        self,
        *,
        body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetEnabledControlOutput, ResetEnabledControlErrorBody]:
        """Resets an enabled control. Does not work for controls implemented with SCPs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetEnabledControlRequest | ResetEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetEnabledControlOutput],
            error_mapper=reset_enabled_control_error_mapper,
            request_options=request_options,
        )

    def update_enabled_control(
        self,
        *,
        body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnabledControlOutput, UpdateEnabledControlErrorBody]:
        """Updates the configuration of an already enabled control. If the enabled control shows an EnablementStatus of
        SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web
        Services Control Tower will not accept the request. If the enabled control shows an EnablementStatus of FAILED,
        Amazon Web Services Control Tower updates the control to match any valid parameters that you supply. If the
        DriftSummary status for the control shows as DRIFTED, you cannot call this API. Instead, you can update the
        control by calling the ResetEnabledControl API. Alternatively, you can call DisableControl and then call
        EnableControl again. Also, you can run an extending governance operation to repair drift. For usage examples,
        see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnabledControlOutput],
            error_mapper=update_enabled_control_error_mapper,
            request_options=request_options,
        )


class AsyncControlsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_control(
        self,
        *,
        body: DisableControlRequest | DisableControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableControlOutput, DisableControlErrorBody]:
        """This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources will vary according
        to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableControlRequest | DisableControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisableControlOutput],
            error_mapper=disable_control_error_mapper,
            request_options=request_options,
        )

    async def enable_control(
        self,
        *,
        body: EnableControlRequest | EnableControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableControlOutput, EnableControlErrorBody]:
        """This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services
        resources on the specified organizational unit and the accounts it contains. The resources created will vary
        according to the control that you specify. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableControlRequest | EnableControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EnableControlOutput],
            error_mapper=enable_control_error_mapper,
            request_options=request_options,
        )

    async def get_control_operation(
        self,
        *,
        body: DisableControlOutput | DisableControlOutputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetControlOperationOutput, GetControlOperationErrorBody]:
        """Returns the status of a particular EnableControl or DisableControl operation. Displays a message in case of
        error. Details for an operation are available for 90 days. For usage examples, see the Controls Reference Guide
        .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-control-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableControlOutput | DisableControlOutputDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetControlOperationOutput],
            error_mapper=get_control_operation_error_mapper,
            request_options=request_options,
        )

    async def get_enabled_control(
        self,
        *,
        body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnabledControlOutput, GetEnabledControlErrorBody]:
        """Retrieves details about an enabled control. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEnabledControlRequest | GetEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnabledControlOutput],
            error_mapper=get_enabled_control_error_mapper,
            request_options=request_options,
        )

    async def list_control_operations(
        self,
        *,
        body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlOperationsOutput, ListControlOperationsErrorBody]:
        """Provides a list of operations in progress or queued. For usage examples, see ListControlOperation examples.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-control-operations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListControlOperationsRequest | ListControlOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListControlOperationsOutput],
            error_mapper=list_control_operations_error_mapper,
            request_options=request_options,
        )

    async def list_enabled_controls(
        self,
        *,
        body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnabledControlsOutput, ListEnabledControlsErrorBody]:
        """Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the
        accounts it contains. For usage examples, see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-enabled-controls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEnabledControlsRequest | ListEnabledControlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnabledControlsOutput],
            error_mapper=list_enabled_controls_error_mapper,
            request_options=request_options,
        )

    async def reset_enabled_control(
        self,
        *,
        body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetEnabledControlOutput, ResetEnabledControlErrorBody]:
        """Resets an enabled control. Does not work for controls implemented with SCPs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetEnabledControlRequest | ResetEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetEnabledControlOutput],
            error_mapper=reset_enabled_control_error_mapper,
            request_options=request_options,
        )

    async def update_enabled_control(
        self,
        *,
        body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnabledControlOutput, UpdateEnabledControlErrorBody]:
        """Updates the configuration of an already enabled control. If the enabled control shows an EnablementStatus of
        SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web
        Services Control Tower will not accept the request. If the enabled control shows an EnablementStatus of FAILED,
        Amazon Web Services Control Tower updates the control to match any valid parameters that you supply. If the
        DriftSummary status for the control shows as DRIFTED, you cannot call this API. Instead, you can update the
        control by calling the ResetEnabledControl API. Alternatively, you can call DisableControl and then call
        EnableControl again. Also, you can run an extending governance operation to repair drift. For usage examples,
        see the Controls Reference Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-enabled-control"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnabledControlOutput],
            error_mapper=update_enabled_control_error_mapper,
            request_options=request_options,
        )
