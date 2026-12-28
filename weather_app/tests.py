from unittest.mock import Mock, patch

import requests
from django.test import SimpleTestCase, override_settings

WEATHER = {
    "name": "Delhi",
    "main": {"temp": 21.4},
    "weather": [{"description": "clear sky", "icon": "01d"}],
}


@override_settings(OPENWEATHER_API_KEY="test-key")
@patch("weather_app.views.requests.get")
class HomeViewTests(SimpleTestCase):
    def test_shows_weather_for_a_city(self, get):
        get.return_value = Mock(status_code=200, json=lambda: WEATHER)
        response = self.client.post("/", {"city": "Delhi"})
        self.assertContains(response, "21 °C")
        self.assertContains(response, "clear sky")
        self.assertEqual(get.call_args.kwargs["params"]["q"], "Delhi")

    def test_first_visit_shows_the_default_city(self, get):
        get.return_value = Mock(status_code=200, json=lambda: WEATHER)
        self.client.get("/")
        self.assertEqual(get.call_args.kwargs["params"]["q"], "Noida")

    def test_unknown_city(self, get):
        get.return_value = Mock(status_code=404)
        response = self.client.post("/", {"city": "Dehli"})
        self.assertContains(response, "was not found")
        self.assertContains(response, "Try another city")

    def test_empty_city_does_not_call_the_api(self, get):
        response = self.client.post("/", {"city": "  "})
        self.assertContains(response, "Please enter a city name.")
        get.assert_not_called()

    def test_network_failure(self, get):
        get.side_effect = requests.ConnectionError("failed with appid=test-key")
        with self.assertLogs("weather_app.views", "ERROR") as logs:
            response = self.client.post("/", {"city": "Delhi"})
        self.assertContains(response, "Could not reach the weather service")
        self.assertNotIn("test-key", " ".join(logs.output))

    def test_unexpected_response(self, get):
        get.return_value = Mock(status_code=200, json=lambda: {})
        with self.assertLogs("weather_app.views", "ERROR"):
            response = self.client.post("/", {"city": "Delhi"})
        self.assertContains(response, "unexpected response")

    @override_settings(OPENWEATHER_API_KEY="")
    def test_missing_api_key(self, get):
        response = self.client.get("/")
        self.assertContains(response, "not configured")
        get.assert_not_called()


class HealthTests(SimpleTestCase):
    def test_health(self):
        self.assertEqual(self.client.get("/health/").content, b"ok")
