import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv

load_dotenv()
CHECK_EVERY_MINUTES = 1
STATE_FILE = "last_alert.json"


def park_alerts():
    key = os.getenv("NPS_API_KEY")
    park_code = requests.request.args.get("parkCode", "").strip()
    fields = "category,title,description"
    url = "https://developer.nps.gov/api/v1/alerts"
    params = {"parkCode": park_code, "api_key": key, "fields": fields}
    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()["data"]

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
        alerts = park_alerts()
    except requests.RequestException as error:
        print("Couldn't get alerts, will try next time:", error)
        return
    print(f"Tonight's alerts: {alerts}")
    if alerts and not already_alerted_today():
        send(f"Alerts: {alerts[0]['category']}\n{alerts[0]['title']}\n{alerts[0]['description']}")
        remember_alert()


if __name__ == "__main__":
    while True:
        check_once()
        time.sleep(CHECK_EVERY_MINUTES * 60)