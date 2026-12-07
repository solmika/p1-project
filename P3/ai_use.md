We used AI to help us implement visual design choices and adapt the timer code from Canvas.

Design chat -- connecting Figma design and its generated CSS code to all the HTML.
https://claude.ai/share/8fdabd68-8f8e-4961-a552-9ee30bcb3565

Depth item & design chat
https://claude.ai/share/5bef82e1-23c2-4fed-ba8f-47fdc6bd34bb

Alerts and JSON files
https://share.google/aimode/S2P1bC7Boj91jM4sL

AI helped us make our depth item -- Python on timer, and we added a small comments in the watcher.py saying what code was AI-generated. 

All AI-generated code was checked by running app.py, opening the app, and seeing if the code works. We did this with watcher.py to check whether a user gets real-time alerts for the saved park and if saving a park updates parks.json file.

Every time we ran watcher.py, I would lose access to the app. We realized that running watcher.py in the same terminal stopped app.py, so we used two separate terminals to fix it.