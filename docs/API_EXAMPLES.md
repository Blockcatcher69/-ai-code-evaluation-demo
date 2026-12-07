# API Request and Response Examples

**All payloads and URLs in this document are illustrative examples.** They are not captured production traffic and do not identify a real service.

## Example request

```python
from api_client import get_grid_status

result = get_grid_status("https://api.example.test/v1/grid/status", timeout=5.0)
print(result)
```

Conceptual HTTP request:
```http
GET /v1/grid/status HTTP/1.1
Host: api.example.test
Accept: application/json
```

## Example successful JSON response

```json
{
  "status": "stable",
  "load_mw": 1234.0
}
```

## Example normalized Python result

```json
{
  "status": "stable",
  "load_mw": 1234.0
}
```

## Representative input behavior

| Input/condition | Expected behavior |
|---|---|
| Valid object with non-empty status and finite load >= 0 | Return normalized two-field dictionary |
| Timeout or connection failure | Raise ApiClientError with a safe message |
| HTTP error status | Raise ApiClientError |
| Invalid JSON or non-object JSON | Raise ApiClientError |
| Missing/blank status | Raise ApiClientError |
| Boolean, negative, NaN, or infinite load | Raise ApiClientError |
| Zero, negative, boolean, NaN, or infinite timeout | Raise ValueError |

The implementation currently validates response fields `status` and `load_mw`; extra response fields are intentionally not propagated.
