import requests
import json
import os

from dotenv import load_dotenv
def parks_by_state(typed_state):
    load_dotenv()
    key = os.getenv("NPS_API_KEY")
    fields = "fullName,description,latlong"
    url = "https://developer.nps.gov/api/v1/parks"
    params = {"stateCode": typed_state, "api_key": key}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Request failed. Your status code is", response.status_code, response.reason)
        return None

    return response.json()["data"]

def parks_by_code(park_code):
    load_dotenv()
    key = os.getenv("NPS_API_KEY")
    fields = "fullName,latlong"
    url = "https://developer.nps.gov/api/v1/parks"
    params = {"parkCode": park_code, "api_key": key, "fields": fields}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Request failed. Your status code is", response.status_code, response.reason)
        return None

    return response.json()["data"]

def get_campgrounds(park_code):
    load_dotenv()
    key = os.getenv("NPS_API_KEY")
    url = "https://developer.nps.gov/api/v1/campgrounds"
    params = {"parkCode": park_code, "api_key": key}
    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        print("Request failed. Your status code is", response.status_code, response.reason)
        return None

    return response.json()["data"]

# def get_activities(park_code):
#     load_dotenv()
#     key = os.getenv("NPS_API_KEY")
#     url = "https://developer.nps.gov/api/v1/activities/parks"
#     params = {"parkCode": park_code, "api_key": key}
#     response = requests.get(url, params=params, timeout=10)

#     if response.status_code != 200:
#         print("Request failed. Your status code is", response.status_code, response.reason)
#         return None

#     return response.json()["data"]

def get_weather(lat, lon, start_date, end_date):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon,
        "daily": ["temperature_2m_max", "temperature_2m_min", "uv_index_max",
                  "wind_speed_10m_max", "precipitation_probability_max"],
        "timezone": "auto",
        "wind_speed_unit": "mph",
        "temperature_unit": "fahrenheit",
        "start_date": start_date,
        "end_date": end_date}
    response = requests.get(url, params=params, timeout=10) # code below was assisted by AI
    if response.status_code != 200:
        print(response.status_code, response.text)   # shows why it failed
        return None

    d = response.json()["daily"]
    days = []
    for i in range(len(d["time"])):
        days.append({
            "date": d["time"][i],
            "max_temp": d["temperature_2m_max"][i],
            "min_temp": d["temperature_2m_min"][i],
            "uv_index": d["uv_index_max"][i],
            "wind": d["wind_speed_10m_max"][i],
            "precip": d["precipitation_probability_max"][i],
        })
    return days