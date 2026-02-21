import urllib.request
import json
from datetime import date as dt_date

# Saint Louis, MO coordinates
LATITUDE = 38.6270
LONGITUDE = -90.1994

# WMO weather condition codes mapped to descriptions
WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Icy fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    77: "Snow grains",
    80: "Slight showers", 81: "Moderate showers", 82: "Violent showers",
    85: "Slight snow showers", 86: "Heavy snow showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Thunderstorm with heavy hail",
}

url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUDE}&longitude={LONGITUDE}"
    f"&current=temperature_2m,apparent_temperature,relative_humidity_2m"
    f",wind_speed_10m,wind_direction_10m,weather_code"
    f"&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max"
    f",wind_speed_10m_max,wind_direction_10m_dominant"
    f"&hourly=relative_humidity_2m"
    f"&temperature_unit=fahrenheit&wind_speed_unit=mph&forecast_days=5"
)

with urllib.request.urlopen(url) as response:
    data = json.loads(response.read())

current = data["current"]
units = data["current_units"]

condition = WMO_CODES.get(current["weather_code"], "Unknown")
wind_dir = current["wind_direction_10m"]
cardinal = ["N","NE","E","SE","S","SW","W","NW"][round(wind_dir / 45) % 8]

print("Current Weather — Saint Louis, MO")
print("=" * 36)
print(f"Condition:    {condition}")
print(f"Temperature:  {current['temperature_2m']}{units['temperature_2m']}")
print(f"Feels like:   {current['apparent_temperature']}{units['apparent_temperature']}")
print(f"Humidity:     {current['relative_humidity_2m']}{units['relative_humidity_2m']}")
print(f"Wind:         {current['wind_speed_10m']} {units['wind_speed_10m']} {cardinal}")

daily = data["daily"]
dunits = data["daily_units"]
hourly_humidity = data["hourly"]["relative_humidity_2m"]

print()
print("5-Day Forecast")
print("=" * 60)
for i in range(5):
    date = daily["time"][i]
    day_condition = WMO_CODES.get(daily["weather_code"][i], "Unknown")
    high = daily["temperature_2m_max"][i]
    low = daily["temperature_2m_min"][i]
    precip = daily["precipitation_probability_max"][i]
    wind = daily["wind_speed_10m_max"][i]
    wind_deg = daily["wind_direction_10m_dominant"][i]
    day_cardinal = ["N","NE","E","SE","S","SW","W","NW"][round(wind_deg / 45) % 8]
    humidity = hourly_humidity[i * 24 + 12]  # noon value for each day

    label = "Today" if i == 0 else dt_date.fromisoformat(date).strftime("%a %b %-d")
    print(f"{label:<10}  {day_condition:<22}  {high:.0f}/{low:.0f}{dunits['temperature_2m_max']}"
          f"  Rain: {precip}%  Humidity: {humidity}%  Wind: {wind:.0f} mph {day_cardinal}")
