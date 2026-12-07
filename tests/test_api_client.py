import unittest
from unittest.mock import Mock, patch
import requests
from api_client import ApiClientError, get_grid_status


class TestGetGridStatus(unittest.TestCase):
    @patch("api_client.requests.get")
    def test_success(self, mock_get):
        response = Mock()
        response.json.return_value = {"status": "stable", "load_mw": 1234}
        mock_get.return_value = response
        self.assertEqual(get_grid_status("https://example.test/status"), {"status": "stable", "load_mw": 1234.0})
        mock_get.assert_called_once_with("https://example.test/status", timeout=5.0)
        response.raise_for_status.assert_called_once()

    @patch("api_client.requests.get")
    def test_http_error(self, mock_get):
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError("details")
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "API request failed"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get", side_effect=requests.Timeout)
    def test_timeout(self, mock_get):
        with self.assertRaisesRegex(ApiClientError, "timed out"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get")
    def test_invalid_json(self, mock_get):
        response = Mock()
        response.json.side_effect = ValueError("bad json")
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "invalid JSON"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get")
    def test_non_object_json(self, mock_get):
        response = Mock()
        response.json.return_value = []
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "JSON object"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get")
    def test_missing_status(self, mock_get):
        response = Mock()
        response.json.return_value = {"load_mw": 5}
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "valid status"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get")
    def test_negative_load(self, mock_get):
        response = Mock()
        response.json.return_value = {"status": "stable", "load_mw": -1}
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "finite and non-negative"):
            get_grid_status("https://example.test/status")

    @patch("api_client.requests.get")
    def test_nan_load(self, mock_get):
        response = Mock()
        response.json.return_value = {"status": "stable", "load_mw": float("nan")}
        mock_get.return_value = response
        with self.assertRaisesRegex(ApiClientError, "finite and non-negative"):
            get_grid_status("https://example.test/status")

    def test_invalid_timeout(self):
        for value in (0, -1, float("inf"), float("nan"), True):
            with self.subTest(timeout=value), self.assertRaises(ValueError):
                get_grid_status("https://example.test/status", timeout=value)


if __name__ == "__main__":
    unittest.main()
