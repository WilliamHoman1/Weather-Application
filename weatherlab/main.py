from weatherlab.weather_app import WeatherWindow
from PySide6.QtWidgets import QApplication

"""This is the main file to run for the program

This file should contain a main function that is run
within the code block of if __name__ == "__main__".
"""

# Remember to flip longitude latitude from csv file to fit National Weather Service format
def main():
    """Plays the main method of the program."""
    app = QApplication([])

    window = WeatherWindow()
    window.show()

    app.exec()


if __name__ == "__main__":
    main()