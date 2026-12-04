import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv
from parks import load_parks

load_dotenv()
CHECK_EVERY_MINUTES = 1
#Added with AI code
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "last_alert.json")


def park_alerts(park_code):
    key = os.getenv("NPS_API_KEY")
    fields = "category,title,description"
    url = "https://developer.nps.gov/api/v1/alerts"
    params = {"parkCode": park_code, "api_key": key, "fields": fields}
    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()["data"]
    
def already_alerted_today(park_code):
    try:
        with open(STATE_FILE) as f:
            data = json.load(f)
            return data.get("date") == str(date.today()) and park_code in data.get("park_codes", {})
    except FileNotFoundError:
        return False          # first run: nothing saved yet

#updated with AI code and copilot help
def remember_alert(park_code, alerts):
    try:
        with open(STATE_FILE) as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}

    if data.get("date") != str(date.today()):
        data = {"date": str(date.today()), "park_codes": {}}

    data["park_codes"][park_code] = alerts
    with open(STATE_FILE, "w") as f:
        json.dump(data, f, indent=2)


def send(message):
    print("ALERT:", message)   # replace this with one of the three options below

#updated with AI code and copilot help
def check_once():
    saved_parks = load_parks()
    if not saved_parks:
        print("No parks saved yet. Add some parks to watch for alerts.")
        return

    for park in saved_parks:
        park_code = park["parkCode"]
        try:
            alerts = park_alerts(park_code)
        except requests.RequestException as error:
            print(f"Couldn't get alerts for {park_code}. We will try to alert you next time.", error)
            continue
        print(f"Tonight's alerts for {park_code}: {alerts}")
        if alerts and not already_alerted_today(park_code):
            send(f"Alerts: {alerts[0]['category']}\n{alerts[0]['title']}\n{alerts[0]['description']}")
        remember_alert(park_code, alerts)


if __name__ == "__main__":
    while True:
        check_once()
        time.sleep(CHECK_EVERY_MINUTES * 60)