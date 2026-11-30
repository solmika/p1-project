1. I understand well the route /results. When a user types in a state abbreviation and presses search, the /result route is the one that handles it. Then the same input goes to the park_by_state() function (the one from api.py where it calls the NPS API for the park results from a specific state). Then the user sees the list of parks and has an option to click on a park they want to find out about more. On the user diagram, the first 4 arrows and 5 box labels point to the /result route. 

When the input is empty -- the search bar is empty then a user will see an error message saying "Type a state (in abbreviated form) to search." This part of the code is handled by app.py in the @app.route("/results") and function results(), where the error message is connected to the home.html, so it can be displayed on the screen for the user. 

When the API fails (no wifi, can't reach NPS) then a user will get a message "Something's down. Please try again in a few minutes.", which is in the same result() function.

In the /result route, the JSON file doesn't exist at all. JSON file is created in the /save route and with parks.py functions when a user saves a park.

One small change: I would probably change the error message from "Something's down. Please try again in a few minutes." to "Please try again in a few minutes, something can't reach the NPS or the wifi is down".

The commit where this code last changed:
https://github.com/solmika/p1-project/commit/093fd70b4099199384a57b92a12dbdce9ca8004c

2. In HW5, the AI review found that an app /result route had an unnecessary POST method. GET is better for viewing pages, and POST for saving and changing data. The way to spot it is asking yourself what each route's function, if it displayes information is GET, but when it saves or changes it is POST. In our project we didn't have this problem because we made sure to not confuse POST with GET. We used the POST method in the /save route, so the user can save a specific park.  


