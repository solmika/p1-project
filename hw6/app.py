import os
from dotenv import load_dotenv
import requests
from flask import Flask, redirect, render_template, request

#from parks import search_parks
from api import parks_by_state, get_campgrounds, get_activities, get_weather, parks_by_code

load_dotenv()
NPS_KEY = os.getenv("NPS_API_KEY")
app = Flask(__name__)

@app.route("/")
def home():
   return render_template("home.html")

@app.route("/results")
def results():
    typed_state = request.args.get("stateCode", "").strip() #info typed in by user
    if not typed_state:
        return render_template("home.html", error="Type a state (in abbreviated form) to search.")
    try:
        parks = parks_by_state(typed_state)
        if not parks:        
            return render_template("home.html", error=f"We couldn't find parks in \"{typed_state}\". Check the spelling or ensure that the state is in abbreviated form.")
    except requests.RequestException:
        return render_template("home.html", error="Something's down. Please try again in a few minutes.")
    return render_template("results.html", state=typed_state, parks=parks)


@app.route("/park-info")
def park_info():
    #Fetch and display information for a specific park based on the provided park code
    park_code = request.args.get("parkCode", "").strip()
    park = parks_by_code(park_code)[0]
    park_name = park["fullName"]
    lat = park["latLong"]["latitude"]
    lon = park["latLong"]["longitude"]
    try:
        campgrounds = get_campgrounds(park_code)
    except requests.RequestException:
        return render_template("home.html", error="Something's down. Please try again in a few minutes.")
    try:
        activities = get_activities(park_code)
    except requests.RequestException:
        return render_template("home.html", error="Something's down. Please try again in a few minutes.")
    # Add logic to fetch and display park information
    return render_template("park_info.html", park_code=park_code, park_name=park_name, campgrounds=campgrounds, activities=activities)

def weather_info():
    # Fetch and display weather information for a specific location based on latitude and longitude
    park_code = request.args.get("parkCode", "").strip()
    park_name = parks_by_code(park_code)[0]["latlong"]
    lat = park_name.split(",")[0]
    lon = park_name.split(",")[1]
    start_date = request.args.get("start_date", "").strip()
    end_date = request.args.get("end_date", "").strip()
    try:
        weather_data = get_weather(lat, lon, start_date, end_date)
    except requests.RequestException:
        return render_template("home.html", error="Something's down. Please try again in a few minutes.")
    return render_template("park_info.html", weather=weather_data)

if __name__ == "__main__":
    app.run(debug=True)
