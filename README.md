<img width="550" height="518" alt="Screenshot 2026-03-10 at 10 37 17 PM" src="https://github.com/user-attachments/assets/c7ad55ca-5197-4a0a-8b34-e6f298d836d9" />

Weather Forecast Application

A Python desktop application that allows users to search for a U.S. city and view weather forecasts using the 
National Weather Service API (weather.gov). The program features a graphical interface built with PySide6 and 
retrieves real-time weather data by converting city/state input into geographic coordinates.
This project demonstrates working with APIs, data parsing, GUI development, and modular Python program design.

Features

-Search weather forecasts by city and state,retrieve real-time forecast data from the weather.gov API, display 7-day weather forecasts, show weather conditions, wind speed, and precipitation chances, display weather icons from the National Weather Service, GUI built with PySide6, organized across multiple modules and classes.

Technologies Used

-	Python, PySide6 (GUI framework)
-	Requests (HTTP API calls)
-	weather.gov API
-	CSV data parsing
-	Object-oriented programming
How It Works
-	The user enters a city and state.
-	The program looks up the latitude and longitude for that location using a local CSV dataset.
-	The coordinates are used to query the National Weather Service API.
-	Weather data is returned in JSON format.
-	The program parses and formats the forecast and displays it in the GUI.


	
Installation
Install the required dependencies:
-		pip install requests
-		pip install PySide6
  
Running the Application
Run the program with:
-		python main.py
This will launch the graphical weather application.
