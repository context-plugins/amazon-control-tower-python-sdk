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
from ..errors.disable_baseline_error import DisableBaselineErrorBody, disable_baseline_error_mapper
from ..errors.enable_baseline_error import EnableBaselineErrorBody, enable_baseline_error_mapper
from ..errors.get_baseline_error import GetBaselineErrorBody, get_baseline_error_mapper
from ..errors.get_baseline_operation_error import GetBaselineOperationErrorBody, get_baseline_operation_error_mapper
from ..errors.get_enabled_baseline_error import GetEnabledBaselineErrorBody, get_enabled_baseline_error_mapper
from ..errors.list_baselines_error import ListBaselinesErrorBody, list_baselines_error_mapper
from ..errors.list_enabled_baselines_error import ListEnabledBaselinesErrorBody, list_enabled_baselines_error_mapper
from ..errors.reset_enabled_baseline_error import ResetEnabledBaselineErrorBody, reset_enabled_baseline_error_mapper
from ..errors.update_enabled_baseline_error import UpdateEnabledBaselineErrorBody, update_enabled_baseline_error_mapper
from ..models.disable_baseline_output import DisableBaselineOutput
from ..models.disable_baseline_request import DisableBaselineRequest, DisableBaselineRequestDict
from ..models.enable_baseline_output import EnableBaselineOutput
from ..models.enable_baseline_request import EnableBaselineRequest, EnableBaselineRequestDict
from ..models.get_baseline_operation_output import GetBaselineOperationOutput
from ..models.get_baseline_operation_request import GetBaselineOperationRequest, GetBaselineOperationRequestDict
from ..models.get_baseline_output import GetBaselineOutput
from ..models.get_baseline_request import GetBaselineRequest, GetBaselineRequestDict
from ..models.get_enabled_baseline_output import GetEnabledBaselineOutput
from ..models.get_enabled_baseline_request import GetEnabledBaselineRequest, GetEnabledBaselineRequestDict
from ..models.list_baselines_output import ListBaselinesOutput
from ..models.list_baselines_request import ListBaselinesRequest, ListBaselinesRequestDict
from ..models.list_enabled_baselines_output import ListEnabledBaselinesOutput
from ..models.list_enabled_baselines_request import ListEnabledBaselinesRequest, ListEnabledBaselinesRequestDict
from ..models.reset_enabled_baseline_output import ResetEnabledBaselineOutput
from ..models.reset_enabled_baseline_request import ResetEnabledBaselineRequest, ResetEnabledBaselineRequestDict
from ..models.update_enabled_baseline_output import UpdateEnabledBaselineOutput
from ..models.update_enabled_baseline_request import UpdateEnabledBaselineRequest, UpdateEnabledBaselineRequestDict
from ..server.server import Server


class Baselines:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BaselinesWithRawResponse(client, server, auth)

    def disable_baseline(
        self,
        *,
        body: DisableBaselineRequest | DisableBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisableBaselineOutput:
        """Disable an EnabledBaseline resource on the specified Target. This API starts an asynchronous operation to
        remove all resources deployed as part of the baseline enablement. The resource will vary depending on the
        enabled baseline. For usage examples, see the Amazon Web Services Control Tower User Guide .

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
        return unwrap(self._with_raw_response.disable_baseline(body=body, request_options=request_options))

    def enable_baseline(
        self,
        *,
        body: EnableBaselineRequest | EnableBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EnableBaselineOutput:
        """Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources
        specified by the Baseline to the specified Target. For usage examples, see the Amazon Web Services Control Tower
        User Guide .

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
        return unwrap(self._with_raw_response.enable_baseline(body=body, request_options=request_options))

    def get_baseline(
        self,
        *,
        body: GetBaselineRequest | GetBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBaselineOutput:
        """Retrieve details about an existing Baseline resource by specifying its identifier. For usage examples, see
        the Amazon Web Services Control Tower User Guide .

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
        return unwrap(self._with_raw_response.get_baseline(body=body, request_options=request_options))

    def get_baseline_operation(
        self,
        *,
        body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBaselineOperationOutput:
        """Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: EnableBaseline,
        DisableBaseline, UpdateEnabledBaseline, ResetEnabledBaseline. A status message is displayed in case of operation
        failure. For usage examples, see the Amazon Web Services Control Tower User Guide .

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
        return unwrap(self._with_raw_response.get_baseline_operation(body=body, request_options=request_options))

    def get_enabled_baseline(
        self,
        *,
        body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEnabledBaselineOutput:
        """Retrieve details of an EnabledBaseline resource by specifying its identifier.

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
        return unwrap(self._with_raw_response.get_enabled_baseline(body=body, request_options=request_options))

    def list_baselines(
        self,
        *,
        body: ListBaselinesRequest | ListBaselinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBaselinesOutput:
        """Returns a summary list of all available baselines. For usage examples, see the Amazon Web Services Control
        Tower User Guide .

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
        return unwrap(self._with_raw_response.list_baselines(body=body, request_options=request_options))

    def list_enabled_baselines(
        self,
        *,
        body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnabledBaselinesOutput:
        """Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the
        corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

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
        return unwrap(self._with_raw_response.list_enabled_baselines(body=body, request_options=request_options))

    def reset_enabled_baseline(
        self,
        *,
        body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetEnabledBaselineOutput:
        """Re-enables an EnabledBaseline resource. For example, this API can re-apply the existing Baseline after a new
        member account is moved to the target OU. For usage examples, see the Amazon Web Services Control Tower User
        Guide .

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
        return unwrap(self._with_raw_response.reset_enabled_baseline(body=body, request_options=request_options))

    def update_enabled_baseline(
        self,
        *,
        body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnabledBaselineOutput:
        """Updates an EnabledBaseline resource's applied parameters or version. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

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
        return unwrap(self._with_raw_response.update_enabled_baseline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> BaselinesWithRawResponse:
        return self._with_raw_response


class AsyncBaselines:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBaselinesWithRawResponse(client, server, auth)

    async def disable_baseline(
        self,
        *,
        body: DisableBaselineRequest | DisableBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisableBaselineOutput:
        """Disable an EnabledBaseline resource on the specified Target. This API starts an asynchronous operation to
        remove all resources deployed as part of the baseline enablement. The resource will vary depending on the
        enabled baseline. For usage examples, see the Amazon Web Services Control Tower User Guide .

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
        return unwrap(await self._with_raw_response.disable_baseline(body=body, request_options=request_options))

    async def enable_baseline(
        self,
        *,
        body: EnableBaselineRequest | EnableBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EnableBaselineOutput:
        """Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources
        specified by the Baseline to the specified Target. For usage examples, see the Amazon Web Services Control Tower
        User Guide .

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
        return unwrap(await self._with_raw_response.enable_baseline(body=body, request_options=request_options))

    async def get_baseline(
        self,
        *,
        body: GetBaselineRequest | GetBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBaselineOutput:
        """Retrieve details about an existing Baseline resource by specifying its identifier. For usage examples, see
        the Amazon Web Services Control Tower User Guide .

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
        return unwrap(await self._with_raw_response.get_baseline(body=body, request_options=request_options))

    async def get_baseline_operation(
        self,
        *,
        body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBaselineOperationOutput:
        """Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: EnableBaseline,
        DisableBaseline, UpdateEnabledBaseline, ResetEnabledBaseline. A status message is displayed in case of operation
        failure. For usage examples, see the Amazon Web Services Control Tower User Guide .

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
        return unwrap(await self._with_raw_response.get_baseline_operation(body=body, request_options=request_options))

    async def get_enabled_baseline(
        self,
        *,
        body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEnabledBaselineOutput:
        """Retrieve details of an EnabledBaseline resource by specifying its identifier.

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
        return unwrap(await self._with_raw_response.get_enabled_baseline(body=body, request_options=request_options))

    async def list_baselines(
        self,
        *,
        body: ListBaselinesRequest | ListBaselinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBaselinesOutput:
        """Returns a summary list of all available baselines. For usage examples, see the Amazon Web Services Control
        Tower User Guide .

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
        return unwrap(await self._with_raw_response.list_baselines(body=body, request_options=request_options))

    async def list_enabled_baselines(
        self,
        *,
        body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnabledBaselinesOutput:
        """Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the
        corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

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
        return unwrap(await self._with_raw_response.list_enabled_baselines(body=body, request_options=request_options))

    async def reset_enabled_baseline(
        self,
        *,
        body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetEnabledBaselineOutput:
        """Re-enables an EnabledBaseline resource. For example, this API can re-apply the existing Baseline after a new
        member account is moved to the target OU. For usage examples, see the Amazon Web Services Control Tower User
        Guide .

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
        return unwrap(await self._with_raw_response.reset_enabled_baseline(body=body, request_options=request_options))

    async def update_enabled_baseline(
        self,
        *,
        body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnabledBaselineOutput:
        """Updates an EnabledBaseline resource's applied parameters or version. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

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
        return unwrap(await self._with_raw_response.update_enabled_baseline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBaselinesWithRawResponse:
        return self._with_raw_response


class BaselinesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_baseline(
        self,
        *,
        body: DisableBaselineRequest | DisableBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableBaselineOutput, DisableBaselineErrorBody]:
        """Disable an EnabledBaseline resource on the specified Target. This API starts an asynchronous operation to
        remove all resources deployed as part of the baseline enablement. The resource will vary depending on the
        enabled baseline. For usage examples, see the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableBaselineRequest | DisableBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisableBaselineOutput],
            error_mapper=disable_baseline_error_mapper,
            request_options=request_options,
        )

    def enable_baseline(
        self,
        *,
        body: EnableBaselineRequest | EnableBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableBaselineOutput, EnableBaselineErrorBody]:
        """Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources
        specified by the Baseline to the specified Target. For usage examples, see the Amazon Web Services Control Tower
        User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableBaselineRequest | EnableBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EnableBaselineOutput],
            error_mapper=enable_baseline_error_mapper,
            request_options=request_options,
        )

    def get_baseline(
        self,
        *,
        body: GetBaselineRequest | GetBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBaselineOutput, GetBaselineErrorBody]:
        """Retrieve details about an existing Baseline resource by specifying its identifier. For usage examples, see
        the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBaselineRequest | GetBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBaselineOutput],
            error_mapper=get_baseline_error_mapper,
            request_options=request_options,
        )

    def get_baseline_operation(
        self,
        *,
        body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBaselineOperationOutput, GetBaselineOperationErrorBody]:
        """Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: EnableBaseline,
        DisableBaseline, UpdateEnabledBaseline, ResetEnabledBaseline. A status message is displayed in case of operation
        failure. For usage examples, see the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-baseline-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBaselineOperationRequest | GetBaselineOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBaselineOperationOutput],
            error_mapper=get_baseline_operation_error_mapper,
            request_options=request_options,
        )

    def get_enabled_baseline(
        self,
        *,
        body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnabledBaselineOutput, GetEnabledBaselineErrorBody]:
        """Retrieve details of an EnabledBaseline resource by specifying its identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnabledBaselineOutput],
            error_mapper=get_enabled_baseline_error_mapper,
            request_options=request_options,
        )

    def list_baselines(
        self,
        *,
        body: ListBaselinesRequest | ListBaselinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBaselinesOutput, ListBaselinesErrorBody]:
        """Returns a summary list of all available baselines. For usage examples, see the Amazon Web Services Control
        Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-baselines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBaselinesRequest | ListBaselinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBaselinesOutput],
            error_mapper=list_baselines_error_mapper,
            request_options=request_options,
        )

    def list_enabled_baselines(
        self,
        *,
        body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnabledBaselinesOutput, ListEnabledBaselinesErrorBody]:
        """Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the
        corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-enabled-baselines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnabledBaselinesOutput],
            error_mapper=list_enabled_baselines_error_mapper,
            request_options=request_options,
        )

    def reset_enabled_baseline(
        self,
        *,
        body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetEnabledBaselineOutput, ResetEnabledBaselineErrorBody]:
        """Re-enables an EnabledBaseline resource. For example, this API can re-apply the existing Baseline after a new
        member account is moved to the target OU. For usage examples, see the Amazon Web Services Control Tower User
        Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetEnabledBaselineOutput],
            error_mapper=reset_enabled_baseline_error_mapper,
            request_options=request_options,
        )

    def update_enabled_baseline(
        self,
        *,
        body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnabledBaselineOutput, UpdateEnabledBaselineErrorBody]:
        """Updates an EnabledBaseline resource's applied parameters or version. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnabledBaselineOutput],
            error_mapper=update_enabled_baseline_error_mapper,
            request_options=request_options,
        )


class AsyncBaselinesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_baseline(
        self,
        *,
        body: DisableBaselineRequest | DisableBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableBaselineOutput, DisableBaselineErrorBody]:
        """Disable an EnabledBaseline resource on the specified Target. This API starts an asynchronous operation to
        remove all resources deployed as part of the baseline enablement. The resource will vary depending on the
        enabled baseline. For usage examples, see the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableBaselineRequest | DisableBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisableBaselineOutput],
            error_mapper=disable_baseline_error_mapper,
            request_options=request_options,
        )

    async def enable_baseline(
        self,
        *,
        body: EnableBaselineRequest | EnableBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableBaselineOutput, EnableBaselineErrorBody]:
        """Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources
        specified by the Baseline to the specified Target. For usage examples, see the Amazon Web Services Control Tower
        User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableBaselineRequest | EnableBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EnableBaselineOutput],
            error_mapper=enable_baseline_error_mapper,
            request_options=request_options,
        )

    async def get_baseline(
        self,
        *,
        body: GetBaselineRequest | GetBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBaselineOutput, GetBaselineErrorBody]:
        """Retrieve details about an existing Baseline resource by specifying its identifier. For usage examples, see
        the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBaselineRequest | GetBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBaselineOutput],
            error_mapper=get_baseline_error_mapper,
            request_options=request_options,
        )

    async def get_baseline_operation(
        self,
        *,
        body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBaselineOperationOutput, GetBaselineOperationErrorBody]:
        """Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: EnableBaseline,
        DisableBaseline, UpdateEnabledBaseline, ResetEnabledBaseline. A status message is displayed in case of operation
        failure. For usage examples, see the Amazon Web Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-baseline-operation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBaselineOperationRequest | GetBaselineOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBaselineOperationOutput],
            error_mapper=get_baseline_operation_error_mapper,
            request_options=request_options,
        )

    async def get_enabled_baseline(
        self,
        *,
        body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnabledBaselineOutput, GetEnabledBaselineErrorBody]:
        """Retrieve details of an EnabledBaseline resource by specifying its identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/get-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnabledBaselineOutput],
            error_mapper=get_enabled_baseline_error_mapper,
            request_options=request_options,
        )

    async def list_baselines(
        self,
        *,
        body: ListBaselinesRequest | ListBaselinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBaselinesOutput, ListBaselinesErrorBody]:
        """Returns a summary list of all available baselines. For usage examples, see the Amazon Web Services Control
        Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-baselines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBaselinesRequest | ListBaselinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBaselinesOutput],
            error_mapper=list_baselines_error_mapper,
            request_options=request_options,
        )

    async def list_enabled_baselines(
        self,
        *,
        body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnabledBaselinesOutput, ListEnabledBaselinesErrorBody]:
        """Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the
        corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-enabled-baselines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnabledBaselinesOutput],
            error_mapper=list_enabled_baselines_error_mapper,
            request_options=request_options,
        )

    async def reset_enabled_baseline(
        self,
        *,
        body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetEnabledBaselineOutput, ResetEnabledBaselineErrorBody]:
        """Re-enables an EnabledBaseline resource. For example, this API can re-apply the existing Baseline after a new
        member account is moved to the target OU. For usage examples, see the Amazon Web Services Control Tower User
        Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetEnabledBaselineOutput],
            error_mapper=reset_enabled_baseline_error_mapper,
            request_options=request_options,
        )

    async def update_enabled_baseline(
        self,
        *,
        body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnabledBaselineOutput, UpdateEnabledBaselineErrorBody]:
        """Updates an EnabledBaseline resource's applied parameters or version. For usage examples, see the Amazon Web
        Services Control Tower User Guide .

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-enabled-baseline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnabledBaselineOutput],
            error_mapper=update_enabled_baseline_error_mapper,
            request_options=request_options,
        )
