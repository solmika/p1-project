## 1. Who it's for: the specific group, and the problem they have:

This app is for national park visitors who want to go camping or do other activities at a national park but want to be prepared for the weather conditions at the park or to visit the park during specific weather conditions. This web app will help them to find weather information at a specific national park on a specific day or days within the next 2 weeks. This enables visitors (hikers, campers, etc) to dress appropriately for the weather and plan accordingly in other ways (such as bringing appropriate camping gear). Our users will also be able to save parks and to see alerts from the National Park Service regarding park closures, severe weather, and other hazards at the parks that have been saved.

## 2. What they get: what your project gives them that they can't get from your sources in separate tabs, or from an app that already exists:

Our app will provide visitors, hikers, and campers with park and weather information all in one place, so they can easily plan their trip and choose to visit a national park when the weather is more ideal for them. In addition, the app allows users to save parks and view National Park Service alerts for those parks in their saved park list instead of requiring the user to check the NPS website to view these alerts.

## 3. Design choices, and why: where it lives (web page, chat, email, a screen, something physical), when it acts, what it remembers, and what happens when things go wrong (the API is down, it finds nothing, the user makes a mistake):

- **Where it lives:** a web page on the national park visitor's laptop, because they plan their trip ahead of time at home.
- **When it acts:** when the national park visitor searches. Alerts appear after a result is selected.
- **What it remembers:** the national park visitor's saved park list (`parks.json`), so they can come back to it while planning, and the alerts that it looks up on a timer (`last_alert.json`).
- **What happens when things go wrong:**
  - The user hits enter when the search field is empty: "Type a state (in abbreviated form) to search."
  - The state doesn't exist or is misspelled: "We couldn't find parks in ... . Check the spelling or ensure that the state is in abbreviated form."
  - An API is down: "Something's down. Please try again in a few minutes." The page doesn't crash.
  - User attempts a weather search but only fills out a date for start date or end date but not both: "Please fill out this field." (at field that was not filled out.)

## 4. Technical choices, and why: your two outside resources, your depth item, and what you save in JSON:

- **NPS (National Park Service) API:** gets a list of parks from the state that the national park visitor types into the search bar. Gets campground information, things to do, and alerts for the park that the  national park visitor selects. Gives the weather API location information.
- **Open Meteo API:** finds weather information at the park location that the  national park visitor selected and for the dates they selected. Weather information included: temperature highs and lows (`temperature_2m_max` and `temperature_2m_min`), UV index (`uv_index_max`), max wind speed (`wind_speed_10m_max`), and chance of precipitation (`precipitation_probability_max`).
- **Saved data:** two JSON files, one the national park visitor's saved park list (`parks.json`), so they can come back to it while planning, and one the alerts that it looks up on a timer (`last_alert.json`).
- API key needed for NPS API, so there's an `.env.example` file that someone cloning the repo needs to acquire an API key for at https://www.nps.gov/subjects/developer/get-started.htm and put it in an `.env` file, assigning the key to the variable `NPS_API_KEY`.

## 5. How to run it

1. Clone the repo and open the folder in VS Code. Run: `git clone (https://github.com/solmika/p1-project.git)`
2. Make a virtual environment: `python3 -m venv .venv`, then `source .venv/bin/activate` (Mac) or `.venv\Scripts\activate` (Windows).
3. Install: `pip install -r requirements.txt`
4. Get a free API key from the National Park Service at https://www.nps.gov/subjects/developer/get-started.htm and put it in an .env file, assigning the key to the variable `NPS_API_KEY`.
5. Run: `cd P3` and then `python -m flask run --debug` in terminal, then open http://127.0.0.1:5000
6. Open `watcher.py` and run it in a separate terminal so that the alerts for saved parks are kept updated.
7. Run the tests: `python3 -m pytest`


## 6. What's hand-written vs. AI-generated: a one-sentence summary and a link to your P3/ai_use.md with more details.:

For hw6: We used Claude-generated AI for park-info.html. The park_info() function in the /park-info route and get_weather() in api.py were also written with some AI help. We also used Copilot suggestions for some functions, primarily those in parks.py. These are detailed in `hw6/ai_use.md`.
Since hw6: we used AI to help us impliment visual design choices and with adapting the timer code from Canvas. `P3/ai_use.md`.

## 7. Limitations: be honest; this is a sign you know your project, not a weakness. 2–4 things it doesn't do well yet, and why. Think about: data (an API with gaps, rate limits, only one city), people (who it doesn't work for yet), and failures you know about but didn't fix. Example: "The trail API has no data outside Washington, so the app only works for local hikes."
 
- Not all available NPS information: doesn't have all the information on National Parks that the NPS website has since this is just a small scale project.
- One saved park list: everyone using the same copy shares one `parks.json`.
- No email alerts: the alerts are shown in the saved park list and not sent to a user's email since that is beyond the scope of this project and we don't know how to save personal data securely.

## 8. Next steps: the 2–3 changes you'd make next, most important first, and what each would fix. At least one should come from your testing with people. Example: "Testers didn't notice the save button, so we'd move it next to each result."

1. Let users login and save parks to their own individual list (a tester noticed that the save list wasn't specific to them, but was shared).
2. Enable users to sign up to receive park alerts to their email address.
3. Deploy the app online so that people can open it from a link.