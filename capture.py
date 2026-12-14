import json
from pathlib import Path
from datetime import datetime, timezone
from api_client import make_request


def capture_snapshot(url, filename):
    result = make_request(url)

    snapshot = {
        "url": url,
        "status_code": result["status_code"],
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "response": result["data"],
        "error": result["error"]
    }

    Path("snapshots").mkdir(exist_ok=True)

    file_path = Path("snapshots") / filename

    with open(file_path, "w") as file:
        json.dump(snapshot, file, indent=4)

    print("Snapshot saved:", file_path)

    if result["error"]:
        print("Request failed:", result["error"])
    else:
        print("Request successful!")
        print("Status Code:", result["status_code"])


capture_snapshot(
    "https://jsonplaceholder.typicode.com/posts/1",
    "post_2.json"
)