
import urllib.request
import json
from datetime import datetime, timezone
from pathlib import Path

url = "https://jsonplaceholder.typicode.com/posts/1"

with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())

    snapshot = {
        "url": url,
        "status_code": response.status,
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "response": data
    }

Path("snapshots").mkdir(exist_ok=True)

with open("snapshots/post_1.json", "w") as file:
    json.dump(snapshot, file, indent=4)

print("Snapshot saved successfully!")
print("Status Code:", snapshot["status_code"])
