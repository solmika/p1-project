import os
from dotenv import load_dotenv
import requests
from flask import Flask, redirect, render_template, request

#from parks import search_parks
from api import parks_by_state
import weather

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


if __name__ == "__main__":
    app.run(debug=True)

@app.route("/park-info")
def park_info():
    park_code = request.args.get("parkCode", "").strip()
    if not park_code:
        return render_template("home.html", error="Invalid park code.")
    # Add logic to fetch and display park information
    return render_template("park_info.html", park_code=park_code)
