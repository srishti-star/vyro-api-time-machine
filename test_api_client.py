
from api_client import make_request


url = "https://jsonplaceholder.typicode.com/posts/1"

result = make_request(url)

print("Status Code:", result["status_code"])

if result["error"]:
    print("Error:", result["error"])
else:
    print("Request successful!")
    print("Response data:")
    print(result["data"])
