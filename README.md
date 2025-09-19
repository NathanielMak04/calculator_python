# Weather API Practice App

A simple Python application that fetches weather data using the OpenWeatherMap API.

## Setup

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)

3. Replace the `api_key` variable in `weather_app.py` with your actual API key

## Usage

Run the application:
```bash
python weather_app.py
```

Enter a city name when prompted to get the current weather information.

## Features

- Fetches current weather data for any city
- Displays temperature, weather conditions, and humidity
- Includes proper error handling for network issues and API errors
- Uses HTTPS for secure API communication

