# Lab 1: Weather Application Program - 55pts
*Computer Science 2*

## Introduction

This lab is our first "medium" assignment. Here you will be creating a real text-based weather application. The
application will have you learn and utilize the following concepts:

1. Collections of data (Examples: Lists, Sets, and Dictionaries).
2. Exception Handling
3. Working with text information
4. Event-driven programming and GUIs
5. Using a real government web API for the weather from the [weather.gov API](https://www.weather.gov/documentation/services-web-api).
    - See FAQ for the API here: [Weather.gov API FAQ Link](https://weather-gov.github.io/api/general-faqs)
6. Parsing data from [US Department of Health and Human Services](https://catalog.data.gov/dataset/places-place-data-gis-friendly-format-2020-release-4a44e) to enable our queries to the weather.gov API.
7. Organizing a project over multiple files using multiple classes.
8. Performing independent research to build a small software project.

## Setup

This lab uses external dependencies that you will need to install. You can
do so by running the following in the virtual environment of your
Python project:

* `pip install requests`
* `pip install PySide6`

## File Overview

* `README.md` - The instructions provided here
* `pyproject.toml` - Information about this as a Python project, including dependencies.
* `weatherlab` directory
  * `weatherlab/demo.py` - A demonstration for using the forecast data and reading the `Places_States_HHS.csv` file.
  * `weatherlab/utils.py` - Contains a function that converts the time string given in the forecast to a format you
  can use in a weather report.
  * `weatherlab/weather_data.py` - Contains the `WeatherData` class, which can get forecast information from the
  National Weather Service API and store that information as a nested dictionary.
  * `weatherlab/weather_app.py` - Where you will complete the `WeatherApp` class that serves as the primary class for organizing
  the program.
      - You are encouraged to make other files, classes, etc. to help you organize your code.
      - This is where you should develop the GUI component of your program.
  * `weatherlab/main.py` - Entry point for the program, where the user runs to start the application.
* `weatherlab/data` directory
  * `weatherlab/data/Plaes_States_HHS.csv` - CSV file formatted from [US Department of Health and Human Services](https://catalog.data.gov/dataset/places-place-data-gis-friendly-format-2020-release-4a44e) that
  provides coordinate data for locations.

```text
The CSV data from the US Department of Health and Human Services is listed as "intended for public access and use" and
provided under the Open Database License and downloaded from Data.gov. It has been modified by selecting a subset of the
columns relevant for the assignment.
```


## Building the Weather Application

<img src="instructions_images/Application_Overview_Diagram.png" alt="Weather application diagram." width="500" aria-describedby="desc"> 
<div id="desc">Figure 1: Application Layout Overview. The application is organized into the multiple components shown.
It should have a top portion for approximately 80-90% of the window displaying information while the bottom portion has
a text entry bar with an enter button at the end. The top portion should be split in half, the left half containing a
text box that acts like a terminal display with the menu options and updates for choices. The right half should have
the top be a text box with the weather forcast information itself when available and the bottom half containing the
provided weather.gov image from the query and a decorative text box with the current city and an emoji representing the
current weather with large font.</div>

You are developing an introductory GUI-based application using PySide6 that allows a user to search for a city and state and get a weather forecast.
The user can then indicate if they want a forecast for the whole week and be given that information.

Your application will work in the following manner:

A user will input a city and state via the text entry field at the bottom when prompted, and your 
program will query the weather.gov API service for the information and provide the weather forecast in a user-friendly
manner. However, the weather.gov API service wants a latitude and longitude for the query. To get this information,
your application will use a local CSV file that contains the latitude and longitude information of cities so you can
provide weather.gov with the information required. 

The application will then send a query request to weather.gov for the forecast and receive information formatted as a JSON string. 
You will then parse the information from weather.gov and provide it to the user in the manner specified
in the instructions. This will involve parsing the forecast and formatting it.

## Formatting and Application Behavior

### Overview - General program behavior

You are provided some starter code for the application. Your application should have the following behavior:

1. First, provide an introduction message for the application including instructions.
2. Second, ask the user to input a city and a state to get a forecast in the box below. One at a time is fine.
3. Provide the user with a menu for them to:
   - Select a forecast from the 7-day forecasts
   - Enter a new City and State
4. When they select a forecast, update the components in the window as follows:
   - The Text-based menu and navigation should indicate that they selected a forecast and provide them with the menu for selecting another forecast or entering a new city and state.
   - The weather forecast textbox should update with the forecast, formatted as described below.
   - The weather.gov images box should display the image representing the weather conditions as provided in the query.
   - The Status Emoji and City textbox should update with the city name and appropriate emoji as described below. 
5. The user can then enter a new command for the text menu to perform a new task.

### Introduction

Here is an example of the format for the introduction

```text
Welcome to the weather application!
          [☀️ - ⛅ - 🌧️]

Please enter a city and state to get a weather forecast:
Enter the State Below!
[USER Enters Georgia]
⭐State found! Enter the city below.
[USER Enters Cartersville]
🌃City found!

Type in a number and press enter to select an option:
1. View a forecast
2. Change the location
```

You can customize this as you wish. But it should include a welcome message as well as emojis related to the weather. 
It needs to be followed by asking for city and a state and then providing a menu to either view one of the forecasts for the
upcoming 7-days, change the location, or exit the program. 

When you select `1` it should bring up a menu like the following example:

```text
Select on of the following forecasts or go back to the main menu:
1. This Afternoon
2. Tonight
3. Sunday
4. Sunday Night
5. Monday
6. Monday Night
7. Tuesday
8. Tuesday Night
9. Wednesday
10. Wednesday Night
11. Thursday
12. Thursday Night
13. Friday
14. Friday Night
15. Back to the Main Menu
```

The options listed should correspond with all the forecast information provided when
getting the JSON information from the weather.gov API query. So for the periods in the
JSON file, it would list out the "name" of each for a user to select. 

Note: You may format this a bit differently if you want. For example, you could ask the user
to type the day of the week and optionally include the word "Night". But you must offer the user
the ability to access each forecast provided from the weather.gov API query and go back to the main
menu.

---

### Forecast TextBox

When a forecast is selected, you should update the weather forecast textbox with the following information:

```text
Here is your weather forecast:
[Weather.gov: name]: [MONTH] [DAY], [YEAR]

Weather: [Weather.gov: shortForecast]
Wind [ONE OF: ↖️, ↗️, ↘️, ↙️, ➡️, ⬅️, ⬆️, ⬇️]: [Weather.gov: windSpeed]
Chance of Precipitation: [Weather.gov: probabilityOfPrecipitation -> value]%

[Weather.gov: detailedForecast; FORMATTED AS A PARAGRAPH]
```

Where:
[INFORMATION] - Is a placeholder
[Weather.gov: dataName] - Is a placeholder for a particular piece of data from the API

#### Specific details:

`[Weather.gov: name]: [MONTH] [DAY], [YEAR]`

Here, the month, day, and year should be formatted as something like: `Feburary 8, 2025`. You
will have to parse the information from the data provided by the Weather.gov API service. For example:

"2025-02-08T16:00:00-05:00" can be translated to February 8, 2025. You can use the `format_datetime`
function in the `utils.py` file to help or write your own function.

---

`Wind [ONE OF: ↖️, ↗️, ↘️, ↙️, ➡️, ⬅️, ⬆️, ⬇️]: [Weather.gov: windSpeed]`

Here you will want to pick one of the directional emojis based on the direction of the wind. For example:
- NE: ↗️
- S: ⬇️
- SW: ↙️

A dictionary will probably be the tool of choice for determining which emoji to use.

---

`Chance of Precipitation: [Weather.gov: probabilityOfPrecipitation -> value]%`

Include this line only if there is a chance of precipitation. If the data from weather.gov has this
component as null, then do not include this line.

---

`[Weather.gov: detailedForecast; FORMATTED AS A PARAGRAPH]`

You will notice in the example data snippets further in the instructions that the detailedForecast string is all one big
line. You will have to convert this string so that it returns a paragraph displayed over multiple lines. See some of the
examples further in the instructions for details under **Example Forecasts**.

### Status Emoji and City Name Textbox

The status emoji and city name textbox should contain an emoji that is related to the short forecast information along
with the name of the city. For example:

`[RELATED EMOJI] [CITY NAME]`

The related emoji should be related to the shortForecast description. For example:
   - Sleet: 🧊
   - Mostly Sunny: ☀️
   - Chance Light Rain: 🌧️

You can have 1 or more emojis, but the requirement is that they are copied of the same related emoji to the short
forecast. 

**Hint:** Use a dictionary to store the lookup information for a particular keyword to return the emoji you want to use.


### Example Forecasts

Here is an example of a weather forecast initially provided to a user and the forecast information that produces it. The
following figure shows a visual diagram and is followed by the data in text form for each component.

<img src="instructions_images/App_Diagram_with_Forecast.png" alt="Example Forecast Weather Application Diagram." width="500" aria-describedby="desc_example"> 
<div id="desc_example">Figure 2: Application Layout Overview of an example forecast. The diagram shows the components
from figure 1, but with information after a forecast is queried and displayed. The text of each component is provided in
the descriptions below this figure along with the image provided in the weather.gov image component. The user has
chosen option 1 for today in the forecast menu.</div>

#### Weather Forecast Textbox
```text
Here is your weather forecast:
Today: February 12, 2025 

Weather: Showers And Thunderstorms Likely ⛈️
Wind ↘️: 5 to 10 mph 
Chance of Precipitation: 80%

Rain showers before 11am, then showers and thunderstorms likely.
Mostly cloudy, with a high near 71. Southeast wind 5 to 10 mph,
with gusts as high as 20 mph. Chance of precipitation is 80%.
New rainfall amounts between a half and three quarters of an inch
possible.
```


#### Data from the Weather API Query
This forecast would be based on the following information from the weather API
```text
"number": 1,
"name": "Today",
"startTime": "2025-02-12T08:00:00-05:00",
"endTime": "2025-02-12T18:00:00-05:00",
"isDaytime": true,
"temperature": 71,
"temperatureUnit": "F",
"temperatureTrend": "",
"probabilityOfPrecipitation": {
    "unitCode": "wmoUnit:percent",
    "value": 80
},
"windSpeed": "5 to 10 mph",
"windDirection": "SE",
"icon": "https://api.weather.gov/icons/land/day/tsra,80/tsra,60?size=medium",
"shortForecast": "Showers And Thunderstorms Likely",
"detailedForecast": "Rain showers before 11am, then showers and thunderstorms likely. Mostly cloudy, with a high near 71. Southeast wind 5 to 10 mph, with gusts as high as 20 mph. Chance of precipitation is 80%. New rainfall amounts between a half and three quarters of an inch possible."
```

#### Status Emoji and City Name Textbox

```text
 ⛈️ Atlanta ⛈️
```

#### Weather.gov Image to Display

<img src="https://api.weather.gov/icons/land/day/tsra,80/tsra,60?size=medium" alt="Thunderstorms 80% chance to 60%" width="80"> 

Note that Atlanta in this case is just an example, I don't actually remember the location I searched for when I had set up
the original versions of the lab so the real weather forecast for Atlanta at that data/time might be different. You need
to have it use the actual city you searched for and got the forecast for.

---

## Grading Rubric

The grading for this assignment is broken down into 2 main categories:

1. [45pts] - The application itself
2. [10pts] - The documentation of the application and its development progress

Here is a more detailed breakdown of the two categories:

### The Application Itself [45pts Total]
The following point categories relate to the application itself.
- [25pts] Behavior - The program presents weather forecasts in the format requested with the functionality requested.
    - Be sure that the menu functionality works, allowing users to select different forecasts as described.
    - Note: Utilizing event-driven programming is in this category.
- [10pts] Code Organization - You organize your code using the class WeatherData from weather_data.py and your GUI components
within 1 or more class in the weather_app.py file. The main.py file is where you run the program to start the application. Your
program uses at least 3 classes you created, not including the WeatherData class. 
- [10pts] GUI Organization - The program's GUI is organized as requested for the layout and behavior of the components.


> [!important]
> The above criteria assumes that your program runs. The following point penalties below are applied if your program
does not run as-is.

- [-10pts Small Issue(s)] Your program source code has 1 or more issues preventing it from running that can be easily and
quickly addressed (as determined by the instructor) so that your code is running.
  - Example: A missing colon or a single indentation issue
- [-45pts Major Issue(s)] Your program source code has significant issues preventing it from running for functioning properly as determined
by the instructor.

Please ensure that your program runs by testing it. The point penalties
above mostly have to do with your source code and would really only occur if you did not run your code before submitting
it or tried to copy and paste it into GitLab directly and did not test the results yourself.

### The Documentation and Development Progress [10pts Total]
The following point categories related to the documentation of the program. Commit counts include those for the prototype
milestone as well.

- [10pts] Your program is well-documented, including docstrings and comments. You have made 4+ commits that showcase your
progress in creating the application where each commit covers a major feature you added or a problem that was solved and
what you did is described in the extended description of the commit.
- [8pts] Your program is well-documented, including docstrings and comments. You have made 3+ commits that showcase your
progress in creating the application where each commit covers a major feature you added or a problem that was solved and
what you did is described in the extended description of the commit.
- [6pts] Your program is well-documented, including docstrings and comments. 
- [4pts] Your program is missing either comments or docstrings.
- [0pts] Your program does not meet any of the above criteria.

## Hints and Suggestions

I would start with testing out the program first, as-is. The starter code includes a `WeatherData` class that as
part of its `from_coordinates` method will query the weather.gov API and return a WeatherData object with the JSON data for the
7-day forecast as a nested dictionary that you can access.

```python=
# Coordinates from https://www.weather.gov/documentation/services-web-api example
data = WeatherData.from_coordinates(39.7456,-97.0892) # Example lookup
data.forecast # Access the forecast data as a nested dictionary
```

The code in `demo.py` demonstrates this by parsing the data and getting certain components of the
forecast to display. 

If you are looking for a starting direction after playing with the code available, I would start by working on how
to parse the `Places_States_HHS.csv` file and get the latitude and longitude for a given query. When you work on this,
think of how you can modularize the code in order to make it easier to maintain. For this, you may want to create a new
class and have the code for doing this task contained in that class.

Note that the file has the data formatted as:

`POINT (longitude latitude)`

You will need to parse that text to get the data.

Another "module" (in a broad organizational sense) to work on would be to try and complete the
program logic using the initial latitude and longitude to test. You may want another class or two to organize this. As
part of this, you will need to figure out how to convert the data presented in the forecast to the format asked of in
the assignment. So for example, how can you convert the time data? How can you see which emoji to add? As you develop
this, check that entering another latitude and longitude a different US location works fine.

## Policy on AI and Collaboration

### Collaboration

For this assignment, you may collaborate with other current GHC CSCI 1302 students, but your code must be your own. So you can ask
for advice and suggestions, but cannot use another student's code.

Examples: Allowed
- Asking another student about their strategy for working with the CSV file.
- Asking another student to help troubleshoot a bug you are encountering.

Examples: Not Allowed
- Copy and pasting code from another student.

### AI

You may use AI as part of your research on programming concepts and strategies. Having AI generate small demos for
features you want to add, learning from them, and then trying to incorporate the concept in your own program is completely
fine and encouraged. Asking AI for feedback on code you wrote and suggestions is also fine and encouraged. But you may
not use AI to try and complete the assignment for you or major components of it as determined by the instructor. If you
are unsure, you should ask the instructor for permission and clarification first. 

Examples: Allowed
- Asking AI to explain how to read a CSV file in Python and suggestions for storing the data.
- Asking AI to create a demo for a PySide6 feature you want to use and explain how the code works for the small demo.
- Asking AI to explain how to use standard library components with examples, like working with time in Python.
- Asking AI for suggestions about code you wrote.

Examples: Not Allowed
- Asking AI to complete the assignment or parts of the assignment for you.

> [!important]
> You are responsible for being able to explain how your code works if asked. I cannot give you a grade if you
cannot explain what you did or do so in an insufficient manner as determined by the instructor. This is part of the
grading process.

## Policy on APIs and Data

You must use the national weather service API for this assignment, a demo of which is provided. Using another service will result in
an award of 0 points for the assignment. You must also use the provided CSV file to get names and locations. Using
another data source or web API to do so will result in 0 points awarded for the assignment.

## Policy on GUI Libraries

For this assignment, you must use PySide6 as the GUI library. You may use the [pyside-designer](https://doc.qt.io/qtforpython-6/tools/pyside-designer.html)
tool to design the library but may not use any paid GUI designers or services. 
