from weatherlab.weather_data import WeatherData
from datetime import datetime
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
    QLineEdit, QPushButton, QSplitter, QLabel
)
from PySide6.QtCore import Qt

class WeatherApp:
    """Controls the weather application itself.

    The primary class for organizing and running the
    weatherlab application itself. This should be where
    pyside6 is used to build the weather application.
    """
    # Gets coordinates from CSV file in correct format
    def get_coordinates(self, city: str, state: str):
        """Get the latitude and longitude coordinates for a city and state."""
        import csv
        import importlib.resources

        with importlib.resources.path("weatherlab.data", "Places_States_HHS.csv") as path:
            with open(path, newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    # Matches city and state (LocationName and StateDesc)
                    if row["LocationName"].strip().lower() == city.strip().lower() and \
                        row["StateDesc"].strip().lower() == state.strip().lower():

                        geo = row ["Geolocation"]


                        geo = geo.replace("POINT (", "").replace(")","")
                        lon, lat = geo.split()

                        return float(lat), float(lon)

        return None
    # Loads the forecast using the correct coordinates
    def load_forecast(self, city: str, state: str):
        """Loads the weather based on coordinated from the weather service."""
        cords = self.get_coordinates(city, state)

        if not cords:
            return None

        lat, lon = cords
        weather = WeatherData.from_coordinates(lat, lon)

        return weather.forecast["properties"]["periods"]

    def format_forecast(self, period):
        """Formats a single forecast period into a display string."""

        name = period["name"]
        start_time = period.get("startTime")
        # Date formatting from startTime
        if start_time:
            dt = datetime.fromisoformat(start_time)
            date = dt.strftime("%B %d, %Y")
            header = f"{name}: {date}"
        else:
            header = name
        short = period["shortForecast"]
        detailed = period["detailedForecast"]
        direction_emojis = {
            "N": "⬆️",
            "S": "⬇️",
            "E": "➡️",
            "W": "⬅️",
            "NE": "↗️",
            "NW": "↖️",
            "SE": "↘️",
            "SW": "↙️"
        }
        wind_direction = period.get("windDirection", "")
        emoji = direction_emojis.get(wind_direction, "")
        wind_speed = period.get("windSpeed", "Unknown")
        precip_value = period.get("probabilityOfPrecipitation", {}).get("value")

        # Only shows precipitation line if it exists
        precip_line = (
        f"Chance of Precipitation: {precip_value}%"
            if precip_value is not None
            else ""
        )
        return f"""
Here is your weather forecast:
{header}

Weather: {short}

Wind {emoji}: {wind_speed}
{precip_line}

{detailed}
        """


class WeatherWindow(QWidget):
    """GUI window for the weather application."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather Application")

        # Main layout
        main_layout = QVBoxLayout()

        #Top of the window
        top_splitter = QSplitter(Qt.Horizontal)

        # Left terminal (menu & messages)
        self.terminal_box = QTextEdit()
        self.terminal_box.setReadOnly(True)
        # Welcome instructions
        self.terminal_box.setPlainText(
"""Welcome to Weather Application!
        
Enter location in format:
City, State
        
Example:
Atlanta, Georgia
            """
        )
        # Right area (forecast + image + status)
        right_splitter = QSplitter(Qt.Vertical)

        # Forecast box (top of right)
        self.forecast_box = QTextEdit()
        self.forecast_box.setReadOnly(True)

        # Image box (middle of right)
        self.image_box = QLabel("Weather image will appear here")
        self.image_box.setAlignment(Qt.AlignCenter)

        # Status box (bottom of right)
        self.status_box = QTextEdit()
        self.status_box.setReadOnly(True)
        self.status_box.setFixedHeight(80)

        # Add widgets to right splitter
        right_splitter.addWidget(self.forecast_box)
        right_splitter.addWidget(self.image_box)
        right_splitter.addWidget(self.status_box)

            # Add to top splitter
        top_splitter.addWidget(self.terminal_box)
        top_splitter.addWidget(right_splitter)

        # Input area (bottom)
        input_layout = QHBoxLayout()

        self.input_box = QLineEdit()
        self.enter_button = QPushButton("Enter")

        # Press enter on keyboard
        self.input_box.returnPressed.connect(self.handle_input)

        input_layout.addWidget(self.input_box)
        input_layout.addWidget(self.enter_button)

        # Added to main layout
        main_layout.addWidget(top_splitter)
        main_layout.addLayout(input_layout)

        self.setLayout(main_layout)

        # Event
        self.enter_button.clicked.connect(self.handle_input)


    def handle_input(self):
        """Handles user input and loads forecast if city/state is provided."""

        user_text = self.input_box.text().strip()

        if not user_text:
            return  # Ignore empty input

        # Expect format: City, State
        if "," in user_text:
            parts = user_text.split(",", 1)
            city = parts[0].strip()
            state = parts[1].strip()

            periods = WeatherApp().load_forecast(city, state)

            if not periods:
                self.terminal_box.append("No forecast found for that location.")
            else:
                first = periods[0]
                formatted = WeatherApp().format_forecast(first)
                self.forecast_box.setPlainText(formatted)

                # Update status (city + emoji placeholder)
                self.status_box.setPlainText(f"{city} ⛅")

        else:
            self.terminal_box.append("Please enter in format: City, State")

        self.input_box.clear()
