import json

FILE = "parks.json"


def load_parks():
    """Return the saved parks, or an empty list if nothing is saved yet."""
    try:
        with open(FILE) as f:
            contents = f.read().strip()
            return json.loads(contents) if contents else []
    except FileNotFoundError:
        return []


def save_parks(parks):
    """Write the whole list back to the file."""
    with open(FILE, "w") as f:
        json.dump(parks, f, indent=2)


def add_to_parks(park):
    """Add one park unless its parkCode is already saved. Returns True if added."""
    parks = load_parks()
    if any(p["parkCode"] == park["parkCode"] for p in parks):
        return False         
    parks.append(park)
    save_parks(parks)                                    
    return True


def remove_from_parks(park_code):
    """Remove a park by its parkCode. Returns True if removed, False if not found."""
    parks = load_parks()
    new_parks = [p for p in parks if p["parkCode"] != park_code]
    if len(new_parks) == len(parks):
        return False
    save_parks(new_parks)
    return True




    

