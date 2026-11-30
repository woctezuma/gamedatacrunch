import unittest
from unittest import mock

import requests

import gamedatacrunch


class TestDownloadMethods(unittest.TestCase):
    def test_get_api_url(self):
        api_url = gamedatacrunch.get_api_url()
        self.assertEqual(api_url, "https://www.gamedatacrunch.com")

    def test_get_api_endpoint(self):
        api_endpoint = gamedatacrunch.get_api_endpoint()
        self.assertEqual(api_endpoint, "/api/steam/catalog")

    @mock.patch("gamedatacrunch.download.requests.get")
    def test_download(self, mock_get):
        dummy_data = {"cached": "20200923", "batch": []}

        mock_response = mock.Mock()
        mock_response.json.return_value = dummy_data
        mock_get.return_value = mock_response

        data = gamedatacrunch.download()

        self.assertEqual(data, dummy_data)
        mock_response.raise_for_status.assert_called_once_with()
        _, kwargs = mock_get.call_args
        self.assertIn("timeout", kwargs)
        self.assertIn("User-Agent", kwargs["headers"])

    @mock.patch("gamedatacrunch.download.requests.get")
    def test_download_raises_on_http_error(self, mock_get):
        mock_response = mock.Mock()
        mock_response.raise_for_status.side_effect = requests.HTTPError("404 Client Error")
        mock_get.return_value = mock_response

        with self.assertRaises(requests.HTTPError):
            gamedatacrunch.download()


if __name__ == "__main__":
    unittest.main()
