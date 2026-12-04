import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "parks.json")


def load_parks():
    """Return the saved parks, or an empty list if nothing is saved yet."""
    try:
        with open(FILE) as f: #opens the json file for reading
            contents = f.read().strip() #reads what is in the json file
            return json.loads(contents) if contents else [] #loads what is in the json file (or an empty list if the file is empty)
    except FileNotFoundError:
        return []


def save_parks(parks):
    """Write the whole list back to the file."""
    with open(FILE, "w") as f: #opens the json file for writing
        json.dump(parks, f, indent=2) #writes the list of parks to the json file with indentation for readability


def add_to_parks(park):
    """Add one park unless its parkCode is already saved. Returns True if added."""
    parks = load_parks() #calls the function to load the current list of saved parks from the json file
    if any(p["parkCode"] == park["parkCode"] for p in parks): #checks if the park is already saved
        return False         #returns False if the park is already saved
    parks.append(park) #adds the new park to the list of saved parks
    save_parks(parks)  #writes the updated list of parks back to the json file
    return True #returns True if the park was successfully added


def remove_from_parks(park_code):
    """Remove a park by its parkCode. Returns True if removed, False if not found."""
    parks = load_parks() #calls the function to load the current list of saved parks from the json file
    new_parks = [p for p in parks if p["parkCode"] != park_code] #creates a new list of parks without the specified park
    if len(new_parks) == len(parks):    #if the new list has the same length as the original list, the park was not found
        return False #returns False if the park was not found
    save_parks(new_parks) #writes the updated list of parks back to the json file
    return True #returns True if the park was successfully removed




    

