# Architecture

## Component diagram

```mermaid
flowchart TD
    A[Caller] --> B[get_grid_status]
    B --> C[Validate timeout]
    C --> D[requests.get with timeout]
    D --> E[HTTP status check]
    E --> F[JSON decoding]
    F --> G[Payload schema and value validation]
    G --> H[Normalized status and load_mw]
    D -. timeout or transport error .-> X[ApiClientError]
    E -. HTTP error .-> X
    F -. invalid JSON .-> X
    G -. invalid fields or values .-> X
```

## Request lifecycle
1. Caller supplies a URL and optional timeout.
2. Client rejects non-numeric, boolean, non-finite, zero, or negative timeout values.
3. HTTP GET is issued with an explicit timeout.
4. HTTP status is checked before parsing.
5. JSON is decoded and required fields are validated.
6. A stable two-field dictionary is returned, or a domain-specific `ApiClientError` is raised.

## Design choices
- Keep transport handling in one small function.
- Normalize expected network and payload failures into a single public exception type.
- Validate untrusted response data before returning it to callers.
- Mock the HTTP boundary in unit tests for deterministic, offline execution.

## Trust boundaries
The URL, network response, JSON document, and all response fields are untrusted inputs. This demonstration does not authenticate to a real grid service and does not control any energy infrastructure.
