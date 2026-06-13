"""
APIs and JSON Intro

This script demonstrates how to fetch data from a public REST API.
It requires the 'requests' library:
pip install requests
"""

import json

def api_example():
    try:
        import requests
        
        print("--- Fetching Data from an API ---")
        
        # We use a public joke API
        url = "https://official-joke-api.appspot.com/random_joke"
        
        print(f"Making request to: {url}...")
        response = requests.get(url)
        
        if response.status_code == 200:
            # Parse the JSON response
            joke_data = response.json()
            
            print("\nReceived JSON Data:")
            print(json.dumps(joke_data, indent=2))
            
            print("\nFormatted Output:")
            print(f"Setup: {joke_data['setup']}")
            print(f"Punchline: {joke_data['punchline']}")
        else:
            print(f"Failed to fetch data. Status code: {response.status_code}")
            
    except ImportError:
        print("The 'requests' library is not installed.")
        print("It is the standard way to make HTTP requests in Python.")
        print("To try this example, run: pip install requests")

if __name__ == "__main__":
    api_example()
