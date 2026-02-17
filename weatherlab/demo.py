import inspect
import importlib.resources

from weatherlab.weather_data import WeatherData


def demo_read_coordinate_file():
    """Example to read a file embedded in a Python project.

    Here, we are using importlib.resources, which is part of
    the standard library to manage resources built into a
    package. Notice how the package argument is written in a
    similar manner to how you write locations when importing
    content from a Python file. The resource argument is the
    file we want to read itself.

    There is also an importlib.resources.read_text function
    you could use.
    """
    with importlib.resources.path("weatherlab.data", "Places_States_HHS.csv") as path:
        with open(path) as file_object:
            file_contents = file_object.read()
    print(file_contents)


def demo_weather_forecast():
    """Example weather report using the WeatherData class

    The main function right now provides a demo of a mini
    weather report example using the results from the
    WeatherData class along with showing what is in the
    data.forecast nested dictionary itself. You should move
    this functionality for the full program to the WeatherApp
    class and complete the program.
    """
    # Coordinates from https://www.weather.gov/documentation/services-web-api example
    data = WeatherData.from_coordinates(39.7456, -97.0892)
    print("Information from the API request itself.")
    print(data.forecast)  # Displays the dictionary itself
    print(data.forecast.keys())  # What is in data.forecast?
    print(data.forecast["properties"].keys())  # What is in data.forecast['properties']?
    print(data.forecast["properties"]["periods"])  # What is in data.forecast['properties']['periods']?
    print(data.forecast["properties"]["periods"][0])  # This is an individual forecast
    # Example of printing out a basic forecast
    forecast_day1 = data.forecast["properties"]["periods"][0]
    # Here is a demo of a basic forecast.
    # Note that it does not yet meet the requirements for the lab
    print(inspect.cleandoc(f"""
    Demo Forecast: {forecast_day1["name"]}
    The temperature is {forecast_day1["temperature"]}{forecast_day1["temperatureUnit"]}
    
    {forecast_day1["detailedForecast"]}
    """))


def main():
    """Feel free to comment out one and run the other to try."""
    demo_read_coordinate_file()
    demo_weather_forecast()


if __name__ == "__main__":
    main()
