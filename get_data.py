import requests
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime, timedelta

# calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# format dates
start_time = week_ago.strftime("%Y-%m-%d")
end_time = today.strftime("%Y-%m-%d")

# correct API request
response = requests.get(
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude=-3.361378&longitude=29.359879"
    f"&daily=temperature_2m_max,temperature_2m_min"
    f"&start_date={start_time}&end_date={end_time}"
)

data = response.json()

# DEBUG (always do this!)
print(data.keys())

# extract daily data
daily_data = data['daily']

# dataframe
my_df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

my_df['date'] = pd.to_datetime(my_df['date'])

print(my_df)

#------------------------------------

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(my_df['date'], my_df['max_temp'], marker='o', label='Max Temp')
plt.plot(my_df['date'], my_df['min_temp'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Bujumbura Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()

#------------------------------------

# Create data folder if it doesn't exist
os.makedirs('data', exist_ok=True)

# Save to CSV
my_df.to_csv('data/bujumbura_weather.csv', index=False)
print("Data saved to data/bujumbura_weather.csv")