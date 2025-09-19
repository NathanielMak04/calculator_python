import requests

def get_weather(api_key, city):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }
    
    try:
        response = requests.get(base_url, params=params)
        data = response.json()
        
        if data.get('cod') == 200:
            weather = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity']
            }
            return weather
        else:
            print(f"API Error: {data.get('message', 'Unknown error')}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        return None
    except KeyError as e:
        print(f"Data parsing error: Missing key {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def main():
    api_key = "721ee1c443c88e3dd5f9157f4045ebb3" 
    
    city = input("Enter city name: ")
    
    weather = get_weather(api_key, city)
    
    if weather:
        print(f"\nWeather in {weather['city']}:")
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Conditions: {weather['description']}")
        print(f"Humidity: {weather['humidity']}%")
    else:
        print("City not found or API error")

if __name__ == "__main__":
    main()