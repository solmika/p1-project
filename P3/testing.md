1. Testing with people: the 3 people from your audience who tried it (how they're in your audience, not their names), what you asked them to do, what you saw, and one change you made because of it.
From Won Kim in class on Nov 23rd: "The app I tested was Christine’s project about National Parks information search. In the main page - search bar and search for state, and you get the list of national parks in that state. When you click on the national park, you would get see a page with more details about the name, address, camp site, things to do. Calendar on the side, you can choose a date and check for weather. You could also input your email to sign up for notification. API used are National parks and weather.
Based on the mock up, it was very straightforward, and self explanatory on the user workflow. It was simple to navigate and go through."

Tester 1 (A friend who enjoys camping): App was straightforward and easy to use. The tester noticed that park and weather info page gave the information one after another which they thought didn't look very good, so we changed it to be in 3 columns instead.

Tester 2 (A friend who enjoys visiting national parks): App was intutive to use, liked the appearance. Noticed that the saved list isn't specific to the user, but was fine with that. Said that they would usually expect weather to be on the left side, but right side was not a problem. Would prefer search results to be on the left instead of centered.

Tester 3 (A UW student that doesn’t know many different national parks): Found the app easy to use, thought the first page looked like early 2000's style. Thought the information was useful and learned more about national parks.

2. Run check: who outside your team ran it on their own computer from your README, where they got stuck, and what you fixed. The teaching team will run it the same way.

They needed to added requirements separately from the requirements.txt and at first were confused about getting the API key, but followed the directions in the README and got their own API key for NPS API.

3. Tests: 
| # | Check | Pass or fail |
|---|---|---|
| 1 |API down --> display a message|pass|
| 2 |start and end date are chosen --> weather loads|pass|
| 3 |pytest: if form loads from "/" route --> form loads|pass|
| 4 |pytest: enter abbreviated state name --> get results|pass|
| 5 |pytest: if no results --> display a message|pass|
