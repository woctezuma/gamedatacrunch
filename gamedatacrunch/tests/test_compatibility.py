import unittest
from unittest import mock

import gamedatacrunch


class TestCompatibilityMethods(unittest.TestCase):
    def get_dummy_app_id(self):
        dummy_app_id = 730
        return dummy_app_id

    def get_dummy_app_name(self):
        dummy_app_name = "Counter-Strike: Global Offensive"
        return dummy_app_name

    def get_dummy_app_slug(self):
        dummy_app_slug = "counter_strike_global_offensive"
        return dummy_app_slug

    def get_dummy_gdc_app(self):
        gdc_app = {}
        gdc_app["i"] = self.get_dummy_app_id()
        gdc_app["n"] = self.get_dummy_app_name()
        gdc_app["s"] = self.get_dummy_app_slug()

        return gdc_app

    def get_dummy_gdc_data(self):
        gdc_data = {}
        gdc_data["batch"] = [
            self.get_dummy_gdc_app(),
            {"i": 10, "n": "Counter-Strike", "s": "counter_strike"},
        ]

        return gdc_data

    def test_convert_app_dict(self):
        gdc_app = self.get_dummy_gdc_app()

        app = gamedatacrunch.convert_app_dict(gdc_app, include_slug=True)
        self.assertEqual(app["appid"], self.get_dummy_app_id())
        self.assertEqual(app["name"], self.get_dummy_app_name())
        self.assertEqual(app["slug"], self.get_dummy_app_slug())

    def test_convert_app_dict_without_slug(self):
        gdc_app = {"i": 730, "n": "Counter-Strike: Global Offensive"}

        app = gamedatacrunch.convert_app_dict(gdc_app, include_slug=False)
        self.assertEqual(app["appid"], self.get_dummy_app_id())
        self.assertEqual(app["name"], self.get_dummy_app_name())
        self.assertNotIn("slug", app)

    @mock.patch("gamedatacrunch.compatibility.load")
    def test_load_as_steam_api(self, mock_load):
        mock_load.return_value = self.get_dummy_gdc_data()

        data = gamedatacrunch.load_as_steam_api()
        self.assertIn("applist", data.keys())
        self.assertIn("apps", data["applist"])
        self.assertEqual(len(data["applist"]["apps"]), 2)

    @mock.patch("gamedatacrunch.compatibility.load")
    def test_load_as_steamspy_api(self, mock_load):
        mock_load.return_value = self.get_dummy_gdc_data()

        data = gamedatacrunch.load_as_steamspy_api()
        self.assertEqual(len(data), 2)

    @mock.patch("gamedatacrunch.compatibility.load")
    def test_check_app_as_steam_api(self, mock_load):
        mock_load.return_value = self.get_dummy_gdc_data()

        data = gamedatacrunch.load_as_steam_api(include_slug=True)

        # Reference: https://stackoverflow.com/a/9542768
        app_index = next(
            i
            for (i, app) in enumerate(data["applist"]["apps"])
            if app["appid"] == self.get_dummy_app_id()
        )

        app = data["applist"]["apps"][app_index]
        self.assertEqual(app["appid"], self.get_dummy_app_id())
        self.assertEqual(app["name"], self.get_dummy_app_name())
        self.assertEqual(app["slug"], self.get_dummy_app_slug())

    @mock.patch("gamedatacrunch.compatibility.load")
    def test_check_app_as_steamsy_api(self, mock_load):
        mock_load.return_value = self.get_dummy_gdc_data()

        data = gamedatacrunch.load_as_steamspy_api(include_slug=True)

        app = data[str(self.get_dummy_app_id())]
        self.assertEqual(app["appid"], self.get_dummy_app_id())
        self.assertEqual(app["name"], self.get_dummy_app_name())
        self.assertEqual(app["slug"], self.get_dummy_app_slug())


if __name__ == "__main__":
    unittest.main()
