import requests
import json
import os

from dotenv import load_dotenv
import pprint

load_dotenv()

def search_parks(term):
    try:
        key = os.getenv("NPS_API_KEY")
        FIELDS = "fullName,description,latLong"
        headers = {"NPS-User-Agent": "HCDE310 student project"}
        url = "https://developer.nps.gov/api/v1/parks"
        params ={"stateCode": term, "fields": FIELDS, "api_key": key}
        r = requests.get(url,params=params,headers=headers,timeout=10)


    except requests.RequestException:  #catches wifi drosp, timeout, etc
        return None


    if r.status_code != 200: #connected by server said "no"!
        return None


    data = r.json() #converts plain wall of text to a python dictionary
   
    complete_results = (data["data"])
    print(f"{len(complete_results)} results found. Results:")
    print()
    return complete_results


results = search_parks("WA")
for c in results:
        print(f"Park name: {c['fullName']}\nDescription: {c['description']}\n")
        latitude, longitude = c['latLong'].split(',')




    

