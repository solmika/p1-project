import json

FILE = "parks.json"


def load_parks():
    """Return the saved parks, or an empty list if nothing is saved yet."""
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_parks(parks):
    """Write the whole list back to the file."""
    with open(FILE, "w") as f:
        json.dump(parks, f, indent=2)


def add_to_parks(park):
    """Add one park (a dict with at least "link") unless it's already saved. Returns True if added."""
    parks = load_parks()
    if any(p["link"] == park["link"] for p in parks):
        return False         
    parks.append(park)
    save_parks(parks)                                    
    return True


def remove_from_parks(link):
    """Remove a park by its link. Returns True if removed, False if not found."""
    parks = load_parks()
    new_parks = [p for p in parks if p["link"] != link]
    if len(new_parks) == len(parks):
        return False
    save_parks(new_parks)
    return True




    

