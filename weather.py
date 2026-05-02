import requests
import sys

API_KEY = "3d4d451c73a05a95692c253f7f03ef22"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "imperial"
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get("cod") != 200:
            print(f"Error: {data.get('message', 'Unknown error')}")
            return
            
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        
        print(f"\n📍 Weather for {city}:")
        print(f"🌡️  Temperature: {temp}°F (feels like {feels_like}°F)")
        print(f"☁️  Conditions: {description.capitalize()}")
        print(f"💧 Humidity: {humidity}%")
        
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again.")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")

if __name__ == "__main__":
    city = input("Enter a city name: ").strip()
    if not city:
        print("Please provide a city name.")
        sys.exit(1)
    get_weather(city)