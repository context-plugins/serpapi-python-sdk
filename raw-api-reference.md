# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [SerpapiClient](serpapi/client.py)

## Account

> Source: [Account](serpapi/apis/account.py)

<details>
<summary><code>def get_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the SerpApi account associated with the API key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.account.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](serpapi/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](serpapi/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](serpapi/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Account information

**On `Failure`**: `error` is <code>[RawError](serpapi/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Search

> Source: [Search](serpapi/apis/search.py)

<details>
<summary><code>def get_search(search_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the JSON results for an asynchronous search by its `search_id`. The `search_id` is returned by /search when `async=true`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.search.with_raw_response.get_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.search.with_raw_response.get_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search_id</code> | <code>str</code> | Identifier of the asynchronous search. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](serpapi/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](serpapi/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](serpapi/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Search result payload

**On `Failure`**: `error` is <code>[RawError](serpapi/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_search(engine: str, *, q: str | None = None, search_query: str | None = None, api_key: str | None = None, location: str | None = None, gl: str | None = None, hl: str | None = None, device: DeviceRunSearchOrStr | None = None, no_cache: bool | None = None, async_: bool | None = None, output: OutputRunSearchOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs a real-time search against the engine specified by the `engine` query parameter. Supports Google, Bing, YouTube, and many other engines. Engine-specific parameters are documented in the SerpApi engine reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.search.with_raw_response.run_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.search.with_raw_response.run_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>engine</code> | <code>str</code> | Search engine identifier (e.g. google, bing, youtube). |
| <code>q</code> | <code>str \| None</code> | Search query (used by most engines except YouTube).<br>**Default**: <code>None</code> |
| <code>search_query</code> | <code>str \| None</code> | Search query used by the YouTube engine.<br>**Default**: <code>None</code> |
| <code>api_key</code> | <code>str \| None</code> | SerpApi private key (may also be supplied via the apiKey security scheme).<br>**Default**: <code>None</code> |
| <code>location</code> | <code>str \| None</code> | Geographic origin for the search.<br>**Default**: <code>None</code> |
| <code>gl</code> | <code>str \| None</code> | Two-letter country code.<br>**Default**: <code>None</code> |
| <code>hl</code> | <code>str \| None</code> | Two-letter language code.<br>**Default**: <code>None</code> |
| <code>device</code> | <code>[DeviceRunSearchOrStr](serpapi/models/enums/device_run_search.py) \| None</code> | Device type to emulate.<br>**Default**: <code>None</code> |
| <code>no_cache</code> | <code>bool \| None</code> | Force fresh (uncached) results.<br>**Default**: <code>None</code> |
| <code>async_</code> | <code>bool \| None</code> | Submit asynchronously and retrieve results later.<br>**Default**: <code>None</code> |
| <code>output</code> | <code>[OutputRunSearchOrStr](serpapi/models/enums/output_run_search.py) \| None</code> | Response format.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](serpapi/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](serpapi/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](serpapi/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Search results

**On `Failure`**: `error` is <code>[RawError](serpapi/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

