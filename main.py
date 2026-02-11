import requests
import os
from twilio.rest import Client

account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")

api_key = os.environ.get("OWM_API_KEY")
# MY_LAT = 49.895138
# MY_LONG = -97.138374

# San Jose USA
MY_LAT = 38
MY_LONG = -122

parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": api_key,
    "cnt": 4
}

response = requests.get(url=f"https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
weather_data = response.json()
weather_list = weather_data["list"]


will_rain = False

for hour_data in weather_list:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700 :
        will_rain = True

client = Client(account_sid, auth_token)
message_content = ""

if will_rain:
    message_content = "It will rain today 🌧️, Take an umbrella!☔"
else:
    message_content = "It will not rain today ☀️, No need for an umbrella!"

message = client.messages.create(
    body=message_content,
    from_="+13613263214",
    to="+14034379147",
)

print(message.status)