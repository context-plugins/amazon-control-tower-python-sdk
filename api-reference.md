# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonControlTowerClient](amazon_control_tower/client.py)

## Baselines

> Source: [Baselines](amazon_control_tower/apis/baselines.py)

<details>
<summary><code>def disable_baseline(*, body: DisableBaselineRequest | DisableBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisableBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disable an EnabledBaseline resource on the specified Target. This API starts an asynchronous operation to remove all resources deployed as part of the baseline enablement. The resource will vary depending on the enabled baseline. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.disable_baseline()
    # TODO: Handle 'response' of type DisableBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.disable_baseline()
    # TODO: Handle 'response' of type DisableBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisableBaselineRequest](amazon_control_tower/models/disable_baseline_request.py) \| [DisableBaselineRequestDict](amazon_control_tower/models/disable_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisableBaselineOutput](amazon_control_tower/models/disable_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[DisableBaselineErrorBody](amazon_control_tower/errors/disable_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_baseline(*, body: EnableBaselineRequest | EnableBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EnableBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources specified by the Baseline to the specified Target. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.enable_baseline()
    # TODO: Handle 'response' of type EnableBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.enable_baseline()
    # TODO: Handle 'response' of type EnableBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EnableBaselineRequest](amazon_control_tower/models/enable_baseline_request.py) \| [EnableBaselineRequestDict](amazon_control_tower/models/enable_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EnableBaselineOutput](amazon_control_tower/models/enable_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[EnableBaselineErrorBody](amazon_control_tower/errors/enable_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_baseline(*, body: GetBaselineRequest | GetBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve details about an existing Baseline resource by specifying its identifier. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.get_baseline()
    # TODO: Handle 'response' of type GetBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.get_baseline()
    # TODO: Handle 'response' of type GetBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetBaselineRequest](amazon_control_tower/models/get_baseline_request.py) \| [GetBaselineRequestDict](amazon_control_tower/models/get_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetBaselineOutput](amazon_control_tower/models/get_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetBaselineErrorBody](amazon_control_tower/errors/get_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_baseline_operation(*, body: GetBaselineOperationRequest | GetBaselineOperationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetBaselineOperationOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: EnableBaseline, DisableBaseline, UpdateEnabledBaseline, ResetEnabledBaseline. A status message is displayed in case of operation failure. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.get_baseline_operation()
    # TODO: Handle 'response' of type GetBaselineOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBaselineOperationErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.get_baseline_operation()
    # TODO: Handle 'response' of type GetBaselineOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBaselineOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetBaselineOperationRequest](amazon_control_tower/models/get_baseline_operation_request.py) \| [GetBaselineOperationRequestDict](amazon_control_tower/models/get_baseline_operation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetBaselineOperationOutput](amazon_control_tower/models/get_baseline_operation_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetBaselineOperationErrorBody](amazon_control_tower/errors/get_baseline_operation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enabled_baseline(*, body: GetEnabledBaselineRequest | GetEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEnabledBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve details of an EnabledBaseline resource by specifying its identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.get_enabled_baseline()
    # TODO: Handle 'response' of type GetEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnabledBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.get_enabled_baseline()
    # TODO: Handle 'response' of type GetEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnabledBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetEnabledBaselineRequest](amazon_control_tower/models/get_enabled_baseline_request.py) \| [GetEnabledBaselineRequestDict](amazon_control_tower/models/get_enabled_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEnabledBaselineOutput](amazon_control_tower/models/get_enabled_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetEnabledBaselineErrorBody](amazon_control_tower/errors/get_enabled_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_baselines(*, body: ListBaselinesRequest | ListBaselinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListBaselinesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a summary list of all available baselines. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.list_baselines()
    # TODO: Handle 'response' of type ListBaselinesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBaselinesErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.list_baselines()
    # TODO: Handle 'response' of type ListBaselinesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBaselinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListBaselinesRequest](amazon_control_tower/models/list_baselines_request.py) \| [ListBaselinesRequestDict](amazon_control_tower/models/list_baselines_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListBaselinesOutput](amazon_control_tower/models/list_baselines_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListBaselinesErrorBody](amazon_control_tower/errors/list_baselines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_enabled_baselines(*, body: ListEnabledBaselinesRequest | ListEnabledBaselinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListEnabledBaselinesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.list_enabled_baselines()
    # TODO: Handle 'response' of type ListEnabledBaselinesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnabledBaselinesErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.list_enabled_baselines()
    # TODO: Handle 'response' of type ListEnabledBaselinesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnabledBaselinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListEnabledBaselinesRequest](amazon_control_tower/models/list_enabled_baselines_request.py) \| [ListEnabledBaselinesRequestDict](amazon_control_tower/models/list_enabled_baselines_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListEnabledBaselinesOutput](amazon_control_tower/models/list_enabled_baselines_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListEnabledBaselinesErrorBody](amazon_control_tower/errors/list_enabled_baselines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_enabled_baseline(*, body: ResetEnabledBaselineRequest | ResetEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResetEnabledBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Re-enables an EnabledBaseline resource. For example, this API can re-apply the existing Baseline after a new member account is moved to the target OU. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.reset_enabled_baseline()
    # TODO: Handle 'response' of type ResetEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEnabledBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.reset_enabled_baseline()
    # TODO: Handle 'response' of type ResetEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEnabledBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResetEnabledBaselineRequest](amazon_control_tower/models/reset_enabled_baseline_request.py) \| [ResetEnabledBaselineRequestDict](amazon_control_tower/models/reset_enabled_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ResetEnabledBaselineOutput](amazon_control_tower/models/reset_enabled_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ResetEnabledBaselineErrorBody](amazon_control_tower/errors/reset_enabled_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_enabled_baseline(*, body: UpdateEnabledBaselineRequest | UpdateEnabledBaselineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateEnabledBaselineOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an EnabledBaseline resource's applied parameters or version. For usage examples, see the Amazon Web Services Control Tower User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.baselines.update_enabled_baseline()
    # TODO: Handle 'response' of type UpdateEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnabledBaselineErrorBody
```

**Async**

```python
try:
    response = await async_client.baselines.update_enabled_baseline()
    # TODO: Handle 'response' of type UpdateEnabledBaselineOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnabledBaselineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateEnabledBaselineRequest](amazon_control_tower/models/update_enabled_baseline_request.py) \| [UpdateEnabledBaselineRequestDict](amazon_control_tower/models/update_enabled_baseline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateEnabledBaselineOutput](amazon_control_tower/models/update_enabled_baseline_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[UpdateEnabledBaselineErrorBody](amazon_control_tower/errors/update_enabled_baseline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Controls

> Source: [Controls](amazon_control_tower/apis/controls.py)

<details>
<summary><code>def disable_control(*, body: DisableControlRequest | DisableControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisableControlOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services resources on the specified organizational unit and the accounts it contains. The resources will vary according to the control that you specify. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.disable_control()
    # TODO: Handle 'response' of type DisableControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.disable_control()
    # TODO: Handle 'response' of type DisableControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisableControlRequest](amazon_control_tower/models/disable_control_request.py) \| [DisableControlRequestDict](amazon_control_tower/models/disable_control_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisableControlOutput](amazon_control_tower/models/disable_control_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[DisableControlErrorBody](amazon_control_tower/errors/disable_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_control(*, body: EnableControlRequest | EnableControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EnableControlOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services resources on the specified organizational unit and the accounts it contains. The resources created will vary according to the control that you specify. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.enable_control()
    # TODO: Handle 'response' of type EnableControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.enable_control()
    # TODO: Handle 'response' of type EnableControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EnableControlRequest](amazon_control_tower/models/enable_control_request.py) \| [EnableControlRequestDict](amazon_control_tower/models/enable_control_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EnableControlOutput](amazon_control_tower/models/enable_control_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[EnableControlErrorBody](amazon_control_tower/errors/enable_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_control_operation(*, body: DisableControlOutput | DisableControlOutputDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetControlOperationOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status of a particular EnableControl or DisableControl operation. Displays a message in case of error. Details for an operation are available for 90 days. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.get_control_operation()
    # TODO: Handle 'response' of type GetControlOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetControlOperationErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.get_control_operation()
    # TODO: Handle 'response' of type GetControlOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetControlOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisableControlOutput](amazon_control_tower/models/disable_control_output.py) \| [DisableControlOutputDict](amazon_control_tower/models/disable_control_output.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetControlOperationOutput](amazon_control_tower/models/get_control_operation_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetControlOperationErrorBody](amazon_control_tower/errors/get_control_operation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enabled_control(*, body: GetEnabledControlRequest | GetEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEnabledControlOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an enabled control. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.get_enabled_control()
    # TODO: Handle 'response' of type GetEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnabledControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.get_enabled_control()
    # TODO: Handle 'response' of type GetEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnabledControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetEnabledControlRequest](amazon_control_tower/models/get_enabled_control_request.py) \| [GetEnabledControlRequestDict](amazon_control_tower/models/get_enabled_control_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEnabledControlOutput](amazon_control_tower/models/get_enabled_control_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetEnabledControlErrorBody](amazon_control_tower/errors/get_enabled_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_control_operations(*, body: ListControlOperationsRequest | ListControlOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListControlOperationsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of operations in progress or queued. For usage examples, see ListControlOperation examples.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.list_control_operations()
    # TODO: Handle 'response' of type ListControlOperationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlOperationsErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.list_control_operations()
    # TODO: Handle 'response' of type ListControlOperationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListControlOperationsRequest](amazon_control_tower/models/list_control_operations_request.py) \| [ListControlOperationsRequestDict](amazon_control_tower/models/list_control_operations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListControlOperationsOutput](amazon_control_tower/models/list_control_operations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListControlOperationsErrorBody](amazon_control_tower/errors/list_control_operations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_enabled_controls(*, body: ListEnabledControlsRequest | ListEnabledControlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListEnabledControlsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.list_enabled_controls()
    # TODO: Handle 'response' of type ListEnabledControlsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnabledControlsErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.list_enabled_controls()
    # TODO: Handle 'response' of type ListEnabledControlsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnabledControlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListEnabledControlsRequest](amazon_control_tower/models/list_enabled_controls_request.py) \| [ListEnabledControlsRequestDict](amazon_control_tower/models/list_enabled_controls_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListEnabledControlsOutput](amazon_control_tower/models/list_enabled_controls_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListEnabledControlsErrorBody](amazon_control_tower/errors/list_enabled_controls_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_enabled_control(*, body: ResetEnabledControlRequest | ResetEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResetEnabledControlOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets an enabled control. Does not work for controls implemented with SCPs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.reset_enabled_control()
    # TODO: Handle 'response' of type ResetEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEnabledControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.reset_enabled_control()
    # TODO: Handle 'response' of type ResetEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEnabledControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResetEnabledControlRequest](amazon_control_tower/models/reset_enabled_control_request.py) \| [ResetEnabledControlRequestDict](amazon_control_tower/models/reset_enabled_control_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ResetEnabledControlOutput](amazon_control_tower/models/reset_enabled_control_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ResetEnabledControlErrorBody](amazon_control_tower/errors/reset_enabled_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_enabled_control(*, body: UpdateEnabledControlRequest | UpdateEnabledControlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateEnabledControlOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of an already enabled control. If the enabled control shows an EnablementStatus of SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web Services Control Tower will not accept the request. If the enabled control shows an EnablementStatus of FAILED, Amazon Web Services Control Tower updates the control to match any valid parameters that you supply. If the DriftSummary status for the control shows as DRIFTED, you cannot call this API. Instead, you can update the control by calling the ResetEnabledControl API. Alternatively, you can call DisableControl and then call EnableControl again. Also, you can run an extending governance operation to repair drift. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.update_enabled_control()
    # TODO: Handle 'response' of type UpdateEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnabledControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.update_enabled_control()
    # TODO: Handle 'response' of type UpdateEnabledControlOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnabledControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateEnabledControlRequest](amazon_control_tower/models/update_enabled_control_request.py) \| [UpdateEnabledControlRequestDict](amazon_control_tower/models/update_enabled_control_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateEnabledControlOutput](amazon_control_tower/models/update_enabled_control_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[UpdateEnabledControlErrorBody](amazon_control_tower/errors/update_enabled_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_control_tower/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LandingZones

> Source: [LandingZones](amazon_control_tower/apis/landing_zones.py)

<details>
<summary><code>def create_landing_zone(*, body: CreateLandingzoneRequest | CreateLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLandingZoneOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a landing zone, based on the parameters specified in the manifest JSON file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.create_landing_zone()
    # TODO: Handle 'response' of type CreateLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLandingZoneErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.create_landing_zone()
    # TODO: Handle 'response' of type CreateLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLandingZoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLandingzoneRequest](amazon_control_tower/models/create_landingzone_request.py) \| [CreateLandingzoneRequestDict](amazon_control_tower/models/create_landingzone_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateLandingZoneOutput](amazon_control_tower/models/create_landing_zone_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[CreateLandingZoneErrorBody](amazon_control_tower/errors/create_landing_zone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_landing_zone(*, body: DeleteLandingzoneRequest | DeleteLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteLandingZoneOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower. Decommissioning a landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you perform this decommissioning process only if you intend to stop using your landing zone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.delete_landing_zone()
    # TODO: Handle 'response' of type DeleteLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLandingZoneErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.delete_landing_zone()
    # TODO: Handle 'response' of type DeleteLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLandingZoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteLandingzoneRequest](amazon_control_tower/models/delete_landingzone_request.py) \| [DeleteLandingzoneRequestDict](amazon_control_tower/models/delete_landingzone_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteLandingZoneOutput](amazon_control_tower/models/delete_landing_zone_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[DeleteLandingZoneErrorBody](amazon_control_tower/errors/delete_landing_zone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_zone(*, body: GetLandingzoneRequest | GetLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetLandingZoneOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about the landing zone. Displays a message in case of error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.get_landing_zone()
    # TODO: Handle 'response' of type GetLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLandingZoneErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.get_landing_zone()
    # TODO: Handle 'response' of type GetLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLandingZoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetLandingzoneRequest](amazon_control_tower/models/get_landingzone_request.py) \| [GetLandingzoneRequestDict](amazon_control_tower/models/get_landingzone_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLandingZoneOutput](amazon_control_tower/models/get_landing_zone_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetLandingZoneErrorBody](amazon_control_tower/errors/get_landing_zone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_zone_operation(*, body: GetLandingzoneOperationRequest | GetLandingzoneOperationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetLandingZoneOperationOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status of the specified landing zone operation. Details for an operation are available for 90 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.get_landing_zone_operation()
    # TODO: Handle 'response' of type GetLandingZoneOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLandingZoneOperationErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.get_landing_zone_operation()
    # TODO: Handle 'response' of type GetLandingZoneOperationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLandingZoneOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetLandingzoneOperationRequest](amazon_control_tower/models/get_landingzone_operation_request.py) \| [GetLandingzoneOperationRequestDict](amazon_control_tower/models/get_landingzone_operation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLandingZoneOperationOutput](amazon_control_tower/models/get_landing_zone_operation_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[GetLandingZoneOperationErrorBody](amazon_control_tower/errors/get_landing_zone_operation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_landing_zone_operations(*, body: ListLandingzoneOperationsRequest | ListLandingzoneOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLandingZoneOperationsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent operation first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.list_landing_zone_operations()
    # TODO: Handle 'response' of type ListLandingZoneOperationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLandingZoneOperationsErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.list_landing_zone_operations()
    # TODO: Handle 'response' of type ListLandingZoneOperationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLandingZoneOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLandingzoneOperationsRequest](amazon_control_tower/models/list_landingzone_operations_request.py) \| [ListLandingzoneOperationsRequestDict](amazon_control_tower/models/list_landingzone_operations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLandingZoneOperationsOutput](amazon_control_tower/models/list_landing_zone_operations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListLandingZoneOperationsErrorBody](amazon_control_tower/errors/list_landing_zone_operations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_landing_zones(*, body: ListLandingzonesRequest | ListLandingzonesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLandingZonesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an ARN for existing accounts that do not yet have a landing zone ARN. Returns one landing zone ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.list_landing_zones()
    # TODO: Handle 'response' of type ListLandingZonesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLandingZonesErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.list_landing_zones()
    # TODO: Handle 'response' of type ListLandingZonesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLandingZonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLandingzonesRequest](amazon_control_tower/models/list_landingzones_request.py) \| [ListLandingzonesRequestDict](amazon_control_tower/models/list_landingzones_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLandingZonesOutput](amazon_control_tower/models/list_landing_zones_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListLandingZonesErrorBody](amazon_control_tower/errors/list_landing_zones_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_landing_zone(*, body: ResetLandingzoneRequest | ResetLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResetLandingZoneOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the parameters specified in the original configuration, which you specified in the manifest file. Nothing in the manifest file's original landing zone configuration is changed during the reset process, by default. This API is not the same as a rollback of a landing zone version, which is not a supported operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.reset_landing_zone()
    # TODO: Handle 'response' of type ResetLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetLandingZoneErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.reset_landing_zone()
    # TODO: Handle 'response' of type ResetLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetLandingZoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResetLandingzoneRequest](amazon_control_tower/models/reset_landingzone_request.py) \| [ResetLandingzoneRequestDict](amazon_control_tower/models/reset_landingzone_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ResetLandingZoneOutput](amazon_control_tower/models/reset_landing_zone_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ResetLandingZoneErrorBody](amazon_control_tower/errors/reset_landing_zone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_landing_zone(*, body: UpdateLandingzoneRequest | UpdateLandingzoneRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateLandingZoneOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone based on the new landing zone version, or on the changed parameters specified in the updated manifest file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.landing_zones.update_landing_zone()
    # TODO: Handle 'response' of type UpdateLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLandingZoneErrorBody
```

**Async**

```python
try:
    response = await async_client.landing_zones.update_landing_zone()
    # TODO: Handle 'response' of type UpdateLandingZoneOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLandingZoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLandingzoneRequest](amazon_control_tower/models/update_landingzone_request.py) \| [UpdateLandingzoneRequestDict](amazon_control_tower/models/update_landingzone_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateLandingZoneOutput](amazon_control_tower/models/update_landing_zone_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[UpdateLandingZoneErrorBody](amazon_control_tower/errors/update_landing_zone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_control_tower/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_control_tower/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_control_tower/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_control_tower/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags associated with the resource. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceOutput](amazon_control_tower/models/list_tags_for_resource_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_control_tower/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies tags to a resource. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to be tagged. |
| <code>body</code> | <code>[TagsRequest](amazon_control_tower/models/tags_request.py) \| [TagsRequestDict](amazon_control_tower/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_control_tower/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource. For usage examples, see the Controls Reference Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Tag keys to be removed from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_control_tower/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_control_tower/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_control_tower/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_control_tower/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_control_tower/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_control_tower/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_control_tower/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

