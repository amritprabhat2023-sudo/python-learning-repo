"""
JSON (JavaScript Object Notation) is the standard format for exchanging
structured data with APIs and config files. The `json` module converts
between Python objects and JSON text (this process is called
serialization/deserialization, or "dumping"/"loading").
"""

import json
import os

DEMO_JSON_FILE = "temp_demo_data.json"


if __name__ == "__main__":
    data = {
        "name": "Amrit",
        "role": "QA Engineer",
        "skills": ["Python", "Automation", "ADO"],
        "active": True,
        "years_experience": 5,
        "manager": None,
    }

    # dumps() -> Python object to a JSON STRING (in memory)
    json_string = json.dumps(data, indent=2)  # indent=2 makes it human-readable
    print("Serialized to JSON string:")
    print(json_string)

    # loads() -> JSON string back to a Python object (dict/list/etc.)
    parsed_back = json.loads(json_string)
    print(f"\nParsed back, type: {type(parsed_back)}, name: {parsed_back['name']}")

    # dump()/load() (no 's') work directly with FILES instead of strings.
    with open(DEMO_JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with open(DEMO_JSON_FILE, "r", encoding="utf-8") as f:
        loaded_from_file = json.load(f)
    print(f"\nLoaded from file: {loaded_from_file['skills']}")

    # --- Nested structures work naturally ---
    nested = {
        "team": "QA",
        "members": [
            {"name": "Amrit", "seniority": "senior"},
            {"name": "Riya", "seniority": "mid"},
        ],
    }
    print("\nNested structure round-trip:")
    print(json.dumps(nested, indent=2))
    print("Second member's name:", json.loads(json.dumps(nested))["members"][1]["name"])

    print("\nPitfall 1: JSON has NO tuple type -- tuples get silently")
    print("converted to JSON arrays (lists) and come back as lists, not tuples.")
    round_tripped = json.loads(json.dumps({"point": (1, 2)}))
    print(f"  Original was a tuple, round-tripped type: {type(round_tripped['point'])}")

    print("\nPitfall 2: json.dumps() fails on objects it doesn't know how to")
    print("serialize (like datetime or custom classes) unless you provide")
    print("a custom `default=` function.")
    import datetime
    try:
        json.dumps({"when": datetime.datetime.now()})
    except TypeError as e:
        print(f"  As expected: {e}")

    os.remove(DEMO_JSON_FILE)
