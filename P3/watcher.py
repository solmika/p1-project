import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv

load_dotenv()
CHECK_EVERY_MINUTES = 60      # set to 1 while you test
FROST_BELOW_C = 2
STATE_FILE = "last_alert.json"


def tonights_low():
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": 47.6553, "longitude": -122.3035,
                "daily": "temperature_2m_min", "forecast_days": 2,
                "timezone": "America/Los_Angeles"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["daily"]["temperature_2m_min"][1]   # tomorrow's low = the coldest point tonight


def already_alerted_today():
    try:
        with open(STATE_FILE) as f:
            return json.load(f).get("date") == str(date.today())
    except FileNotFoundError:
        return False          # first run: nothing saved yet


def remember_alert():
    with open(STATE_FILE, "w") as f:
        json.dump({"date": str(date.today())}, f)


def send(message):
    print("ALERT:", message)   # replace this with one of the three options below


def check_once():
    try:
        low = tonights_low()
    except requests.RequestException as error:
        print("Couldn't get the forecast, will try next time:", error)   # don't crash
        return
    print(f"Tonight's low: {low} C")
    if low < FROST_BELOW_C and not already_alerted_today():
        send(f"Frost tonight ({low} C). Cover the seedlings!")
        remember_alert()


if __name__ == "__main__":
    while True:
        check_once()
        time.sleep(CHECK_EVERY_MINUTES * 60)