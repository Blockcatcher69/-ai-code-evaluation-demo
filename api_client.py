import math
from typing import Any

import requests


class ApiClientError(Exception):
    """Raised when an API response cannot be used safely."""


def get_grid_status(url: str, timeout: float = 5.0) -> dict[str, Any]:
    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool):
        raise ValueError("timeout must be a positive finite number")
    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("timeout must be a positive finite number")
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
    except requests.Timeout as exc:
        raise ApiClientError("API request timed out") from exc
    except requests.RequestException as exc:
        raise ApiClientError("API request failed") from exc
    try:
        data = response.json()
    except ValueError as exc:
        raise ApiClientError("API returned invalid JSON") from exc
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
    return {"status": status, "load_mw": float(load)}
