"""
Automation & Scripting Intro

This script demonstrates basic file automation and web scraping.
For web scraping, you would need to install requests and beautifulsoup4:
pip install requests beautifulsoup4
"""

import os

def file_automation_example():
    print("--- File Automation ---")
    # Create a dummy file
    filename = "dummy_automation_file.txt"
    with open(filename, 'w') as f:
        f.write("Hello, Automation!")
    
    print(f"Created file: {filename}")
    
    # Read it back
    with open(filename, 'r') as f:
        content = f.read()
    print(f"Read from file: {content}")
    
    # Clean up
    os.remove(filename)
    print(f"Deleted file: {filename}\n")

def web_scraping_example():
    print("--- Web Scraping ---")
    try:
        import requests
        
        # We'll ping a very simple API for demonstration
        response = requests.get("https://api.github.com")
        if response.status_code == 200:
            print("Successfully connected to GitHub API!")
            print("Some data returned:")
            # Just print a slice of the JSON response
            data = response.json()
            for k, v in list(data.items())[:3]:
                print(f"  {k}: {v}")
                
    except ImportError:
        print("The 'requests' library is not installed.")
        print("To try this example, run: pip install requests")

def main():
    file_automation_example()
    web_scraping_example()

if __name__ == "__main__":
    main()
