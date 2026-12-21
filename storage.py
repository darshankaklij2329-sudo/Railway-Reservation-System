import json
import os


FILE_PATH = "data/bookings.json"


def load_bookings():

    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_bookings(bookings):

    os.makedirs("data", exist_ok=True)

    with open(FILE_PATH, "w") as file:
        json.dump(bookings, file, indent=4)