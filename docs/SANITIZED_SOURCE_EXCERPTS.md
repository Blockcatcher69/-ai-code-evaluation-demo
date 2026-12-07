# Sanitized Source Excerpts

These excerpts are copied from the public demo source. They contain no credentials, personal data, or private endpoint configuration. They are focused excerpts, not complete files.

## 1. Explicit timeout at the HTTP boundary

```python
response = requests.get(url, timeout=timeout)
response.raise_for_status()
```

**Why it matters:** a bounded timeout prevents a network call from waiting indefinitely; checking the status prevents an HTTP error response from being treated as a successful payload.

## 2. Normalize transport failures

```python
except requests.Timeout as exc:
    raise ApiClientError("API request timed out") from exc
except requests.RequestException as exc:
    raise ApiClientError("API request failed") from exc
```

**Why it matters:** callers receive a stable application-level exception instead of depending on transport-library exception details.

## 3. Validate untrusted response values

```python
if not isinstance(data, dict):
    raise ApiClientError("API response must be a JSON object")
status = data.get("status")
load = data.get("load_mw")
if not isinstance(status, str) or not status.strip():
    raise ApiClientError("API response is missing a valid status")
if isinstance(load, bool) or not isinstance(load, (int, float)):
    raise ApiClientError("API response is missing a valid load_mw")
if not math.isfinite(load) or load < 0:
    raise ApiClientError("API response load_mw must be finite and non-negative")
```

**Why it matters:** JSON is untrusted input. Shape, type, and domain constraints are checked before the data is returned to downstream code.

## 4. Deterministic test boundary

```python
@patch("api_client.requests.get")
def test_timeout(self, mock_get):
    mock_get.side_effect = requests.Timeout
    with self.assertRaisesRegex(ApiClientError, "timed out"):
        get_grid_status("https://example.test/status")
```

**Why it matters:** mocking isolates the code under evaluation from external services and makes the failure mode reproducible.

## Security and privacy note
The demo uses example.test/example URLs and mock responses. Do not add real credentials, personal data, production endpoint URLs, or customer information to public source excerpts.
