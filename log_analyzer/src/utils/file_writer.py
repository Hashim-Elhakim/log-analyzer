import json


def write_json_report(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
