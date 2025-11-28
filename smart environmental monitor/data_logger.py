import json
from datetime import datetime

def log_data(data):
    data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("sensor_data.json", "a") as f:
        f.write(json.dumps(data) + "\n")
