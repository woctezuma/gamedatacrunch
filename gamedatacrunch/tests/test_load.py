import copy
import importlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gamedatacrunch

load_module = importlib.import_module("gamedatacrunch.load")

DUMMY_DATA = {
    "cached": "20200923",
    "batch_1": [
        {"i": "730", "n": "Counter-Strike: Global Offensive", "s": "counter_strike_global_offensive"},
    ],
    "batch_2": [
        {"i": "10", "n": "Counter-Strike", "s": "counter_strike"},
    ],
}


class TestLoadMethods(unittest.TestCase):
    @mock.patch.object(load_module, "download")
    def test_load_downloads_and_caches(self, mock_download):
        mock_download.return_value = copy.deepcopy(DUMMY_DATA)

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = str(Path(tmp_dir) / "gamedatacrunch.json")

            data = gamedatacrunch.load(file_name=file_name)

            self.assertTrue(Path(file_name).exists())

        self.assertNotIn("cached", data)
        self.assertEqual(len(data), 2)

    def test_load_from_cache(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = str(Path(tmp_dir) / "gamedatacrunch.json")
            with Path(file_name).open("w", encoding="utf8") as f:
                json.dump(DUMMY_DATA, f)

            data = gamedatacrunch.load(file_name=file_name)

        self.assertNotIn("cached", data)
        self.assertEqual(len(data), 2)

    @mock.patch.object(load_module, "download")
    def test_load_does_not_cache_empty_download(self, mock_download):
        mock_download.return_value = None

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = str(Path(tmp_dir) / "gamedatacrunch.json")

            with self.assertRaises(RuntimeError):
                gamedatacrunch.load(file_name=file_name)

            self.assertFalse(Path(file_name).exists())

    @mock.patch.object(load_module, "download")
    def test_load_creates_missing_parent_directories(self, mock_download):
        mock_download.return_value = copy.deepcopy(DUMMY_DATA)

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = str(Path(tmp_dir) / "nested" / "dir" / "gamedatacrunch.json")

            data = gamedatacrunch.load(file_name=file_name)

            self.assertTrue(Path(file_name).exists())

        self.assertNotIn("cached", data)
        self.assertEqual(len(data), 2)

    @mock.patch.object(load_module, "download")
    def test_load_app_ids(self, mock_download):
        mock_download.return_value = copy.deepcopy(DUMMY_DATA)

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = str(Path(tmp_dir) / "gamedatacrunch.json")

            app_ids = gamedatacrunch.load_app_ids(file_name=file_name, verbose=False)

        self.assertEqual(app_ids, [10, 730])


if __name__ == "__main__":
    unittest.main()
