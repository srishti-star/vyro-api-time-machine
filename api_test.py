
import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())

    print("Status Code:", response.status)
    print("API Response:")
    print(data)
