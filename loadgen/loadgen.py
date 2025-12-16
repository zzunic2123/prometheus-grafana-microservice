import time
import random
import requests

BASE_URL = "http://app:5000"

TRAFFIC_PROFILE = {
    "/": 0.7,
    "/health": 0.1,
    "/error": 0.2,
}

REQUESTS_PER_SECOND = 15


def pick_endpoint():
    r = random.random()
    cumulative = 0.0
    for endpoint, weight in TRAFFIC_PROFILE.items():
        cumulative += weight
        if r <= cumulative:
            return endpoint
    return "/"


def main():
    print("Starting load generator...")
    interval = 1.0 / REQUESTS_PER_SECOND

    while True:
        endpoint = pick_endpoint()
        try:
            requests.get(BASE_URL + endpoint, timeout=1)
        except Exception as e:
            print(f"Request failed: {e}")

        time.sleep(interval)


if __name__ == "__main__":
    main()
