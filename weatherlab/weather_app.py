from weatherlab.weather_data import WeatherData
from datetime import datetime
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
    QLineEdit, QPushButton, QSplitter, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QFont
import requests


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

class ForecastFormatter:
    """Handles formatting of weather forecast information."""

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
        detailed_raw = period["detailedForecast"]
        detailed = detailed_raw.replace(". ", ".\n")
        # Added emojis for wind direction to meet requirements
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
        """Initialize the window."""
        super().__init__()
        self.weather_app = WeatherApp()
        self.formatter = ForecastFormatter()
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
"""Welcome to the Weather Application!
        ☀️  ⛅  🌧️  ⛈️  ❄️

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

        # Increase size of decorative text box where city is displayed
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.status_box.setFont(font)
        self.status_box.setAlignment(Qt.AlignCenter)

        # Added to main layout
        main_layout.addWidget(top_splitter)
        main_layout.addLayout(input_layout)

        self.setLayout(main_layout)

        # Event
        self.enter_button.clicked.connect(self.handle_input)
        # Periods of time

        self.periods = []
        self.current_city = ""
        self.current_state = ""
        self.current_mode = "location"  # location, main_menu, forecast_menu

    def handle_input(self):
        """Handles user input and manages menu navigation."""

        user_text = self.input_box.text().strip()

        if not user_text:
            return


        # Location entry query
        if self.current_mode == "location":
        # Has to be separated by comma
            if "," not in user_text:
                self.terminal_box.append("Please enter in format: City, State")
                self.input_box.clear()
                return

            city, state = user_text.split(",", 1)
            city = city.strip()
            state = state.strip()

            periods = self.weather_app.load_forecast(city, state)

            if not periods:
                self.terminal_box.append("No forecast found for that location.")
                self.input_box.clear()
                return

            # Save state
            self.periods = periods
            self.current_city = city
            self.current_state = state
            self.current_mode = "main_menu"
            # Asks user to view forecasts or change location
            self.terminal_box.append(
                f"🌃 City found: {city}, {state}\n\n"
                "Type a number and press Enter:\n"
                "1. View Forecasts\n"
                "2. Change Location\n"
            )

            self.input_box.clear()
            return


        # Main menu
        if self.current_mode == "main_menu":

            if user_text == "1":
                self.show_forecast_menu()

            elif user_text == "2":
                self.current_mode = "location"
                self.terminal_box.append("\nEnter new City, State:")

            else:
                self.terminal_box.append("Invalid option. Please enter 1 or 2.")

            self.input_box.clear()
            return

        # Chose day of forecast
        if self.current_mode == "forecast_menu":

            if not user_text.isdigit():
                self.terminal_box.append("Please enter a valid number.")
                self.input_box.clear()
                return

            choice = int(user_text)

            # Select forecast logic
            if 1 <= choice <= len(self.periods):

                selected = self.periods[choice - 1]
                formatted = self.formatter.format_forecast(selected)
                self.forecast_box.setPlainText(formatted)

                # Update image + emoji status
                self.update_status(selected)
                self.show_image(selected)

                self.terminal_box.append(
                    "\nForecast selected.\n"
                    "Select another forecast or:\n"
                    f"{len(self.periods) + 1}. Back to Main Menu"
                )

            # Back to main menu
            elif choice == len(self.periods) + 1:

                self.current_mode = "main_menu"
                self.terminal_box.append(
                    "\nMain Menu:\n"
                    "1. View Forecasts\n"
                    "2. Change Location\n"
                )

            else:
                self.terminal_box.append("Invalid option.")

            self.input_box.clear()
            return

    def show_forecast_menu(self):
        """Displays menu of available weather forecast periods, retrieved from
        the Weather.gov API."""
        self.current_mode = "forecast_menu"

        menu_text = "Select one of the forecasts:\n"
        for i, period in enumerate(self.periods):
            menu_text += f"{i + 1}. {period['name']}\n"

        menu_text += f"{len(self.periods) + 1}. Back to Main Menu\n"

        self.terminal_box.append(menu_text)

    def show_image(self, period):
        """Shows image to go along with weather information.
        Includes exception handling if Weather.gov API is down."""
        icon_url = period.get("icon")
        if not icon_url:
            return

        try:
            response = requests.get(icon_url)
            pixmap = QPixmap()
            pixmap.loadFromData(response.content)
            self.image_box.setPixmap(pixmap)
        except Exception:
            self.image_box.setText("Image could not be loaded.")

    def update_status(self, period):
        """Updates weather status by displaying emoji"""
        short = period.get("shortForecast", "").lower()

        emoji_map = {
            "sunny": "☀️",
            "rain": "🌧️",
            "thunder": "⛈️",
            "snow": "❄️",
            "cloud": "☁️",
            "sleet": "🧊"
        }

        emoji = "⛅"
        for key in emoji_map:
            if key in short:
                emoji = emoji_map[key]
                break

        # Displays city with emojis
        self.status_box.setPlainText(f"{emoji} {self.current_city} {emoji}")
        self.status_box.setAlignment(Qt.AlignCenter)
        self.status_box.setFont(QFont("Arial", 30))