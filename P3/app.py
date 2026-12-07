import os
from dotenv import load_dotenv
import requests
from flask import Flask, json, redirect, render_template, request

from api import parks_by_state, get_campgrounds, get_activities, get_weather, parks_by_code
from parks import load_parks, add_to_parks, remove_from_parks
from watcher import check_once

load_dotenv()
NPS_KEY = os.getenv("NPS_API_KEY")
app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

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


from datetime import date, timedelta   # add this at the TOP of app.py, with your other imports

@app.route("/park-info")
#helped with AI code
def park_info():
    park_code = request.args.get("parkCode", "").strip()

    # 1.Read the dates from the URL (right after park_code)
    start_date = request.args.get("start_date", "").strip()
    end_date = request.args.get("end_date", "").strip()

    try:
        parks = parks_by_code(park_code)
        if not parks:
            return render_template("home.html", error="We couldn't find that park.")
        park = parks[0]
        park_name = park["fullName"]

        campgrounds = get_campgrounds(park_code)
        activities = get_activities(park_code)

        # 2. Weather block (after campgrounds/activities, still inside the try)
        weather = None
        weather_error = None
        if start_date and end_date:
            if end_date < start_date:
                weather_error = "The end date can't be before the start date."
            elif park.get("latitude") and park.get("longitude"):
                weather = get_weather(park["latitude"], park["longitude"], start_date, end_date)
                return render_template("park-info.html", park_code=park_code, park_name=park_name,
                        campgrounds=campgrounds, activities=activities,
                        weather=weather, weather_error=weather_error,
                         start_date=start_date, end_date=end_date,)
                
            else:
                if weather is None:
                    weather_error = "Couldn't load weather for those dates."
                    return render_template("park-info.html",park_code=park_code, park_name=park_name,
                            campgrounds=campgrounds, activities=activities,
                            weather=weather, weather_error=weather_error,
                            start_date=start_date, end_date=end_date,)

    except requests.RequestException:
        return render_template("home.html", error="Something's down. Please try again in a few minutes.")

    # 3.Pass everything to the template (replace your old return line)
    today = date.today()
    return render_template("park-info.html",
        park_code=park_code, park_name=park_name,
        campgrounds=campgrounds, activities=activities,
        weather=weather, weather_error=weather_error,
        start_date=start_date, end_date=end_date,
        min_date=today.isoformat(),
        max_date=(today + timedelta(days=14)).isoformat())

@app.route("/save", methods=["POST"])
def save():
    park_code = request.form.get("parkCode", "").strip()
    park_name = request.form.get("park_name", "").strip()
    if park_code:
        add_to_parks({"parkCode": park_code, "park_name": park_name})
        check_once()
    return redirect("/saved-parks")


@app.route("/remove", methods=["POST"])
def remove():
    remove_from_parks(request.form.get("parkCode", ""))
    return redirect("/saved-parks")

# helped with AI 
@app.route("/saved-parks")
def saved_parks():
    parks = load_parks()
    try:
        with open(os.path.join(BASE_DIR, "last_alert.json")) as f:
            state = json.load(f).get("park_codes", {})
    except FileNotFoundError:
        state = {}
    for p in parks:
        p["alerts"] = state.get(p["parkCode"], [])
    return render_template("saved-parks.html", parks=parks)


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=5001)  # use_reloader=True means the server will restart when you change code
    
    
