import requests
import time
import random

def simulate_visits(url, num_visits):
    """
    Simulates visiting a website a specified number of times.

    Args:
        url (str): The full URL of the website to visit.
        num_visits (int): The number of times to visit the site.
    """
    print(f"--- Starting simulation for {url} ---")
    
    if not url.startswith('http'):
        print("Error: Please provide a full URL (e.g., 'https://...').")
        return

    for i in range(1, num_visits + 1):
        try:
            response = requests.get(url)
            print(f"Visit {i}/{num_visits}: Status Code {response.status_code}")
            sleep_time = random.uniform(1, 3)
            time.sleep(sleep_time)

        except requests.exceptions.RequestException as e:
            print(f"Visit {i}/{num_visits}: Failed to connect. Error: {e}")
            break 

    print("--- Simulation complete. ---")




if __name__ == "__main__":
    WEBSITE_URL = "https://sbacchus91.github.io/ecomm-tagging/" 
    NUMBER_OF_VISITS = 5
    simulate_visits(WEBSITE_URL, NUMBER_OF_VISITS)