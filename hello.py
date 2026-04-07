import requests

def get_weather(latitude, longitude):
    response =requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m")
    data = response.json()
    return data['hourly']['temperature_2m'][0]  # Get the current temperature



paris_temp = get_weather(48.8566, 2.3522)
tokyo_temp = get_weather(35.6895, 139.6917)
london_temp = get_weather(51.5074, -0.1278)

print(f"Current temperature in Paris: {paris_temp}°C")
print(f"Current temperature in Tokyo: {tokyo_temp}°C") 
print(f"Current temperature in London: {london_temp}°C")

