import sys

import requests
import time


class WeatherData:
    """Queries for a forecast given the latitude and longitude.

    Handles requests to the national weather service API for
    weather forecasts.
    """
    # Description of our program when we make requests
    user_agent_header: dict = {"User-Agent": "Weather Application Lab"}

    def __init__(self, forecast_data: dict):
        # Formats the latitude and longitude for the query
        self.forecast: dict = forecast_data

    @classmethod
    def from_coordinates(cls, latitude: float, longitude: float) -> "WeatherData":
        """Creates a WeatherData object from a latitude and longitude."""
        # Format the coordinates to 4 decimal places max but remove trailing 0s
        formatted_latitude: str = str(round(latitude, 4))
        formatted_longitude: str = str(round(longitude, 4))
        formatted_url: str = f"https://api.weather.gov/points/{formatted_latitude},{formatted_longitude}" # Make sure it's correct from csv file
        try:
            # Make a request for the location data as a nested dictionary
            location: dict = cls.api_request(formatted_url)
            time.sleep(0.5)  # Wait to help avoid spamming server
            # Make a request for the forecast itself as a nested dictionary
            forecast: dict = cls.api_request(location["properties"]["forecast"])
        except requests.exceptions.RequestException as e:
            print(f"Failed to get weather data for coordinates: {latitude}, {longitude}",
                  file=sys.stderr)  # Prints to an error output (stderr)
            raise e
        else:  # Only runs if try is successful
            return cls(forecast)

    @classmethod
    def api_request(cls, url: str) -> dict:
        """Makes an API request and returns the JSON response"""
        response: requests.Response = requests.get(url, headers=cls.user_agent_header)
        response.raise_for_status()
        return response.json()

    def __str__(self):
        return str(self.forecast)


if __name__ == "__main__":
    data = WeatherData.from_coordinates(10000, -85.5270288)
    print(data.forecast)
