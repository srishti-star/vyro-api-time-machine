
response = {
    "status_code": 404,
    "response_time": 0.32,
    "success": False
}


def analyze_response(data):

    status = data["status_code"]
    response_time = data["response_time"]

    if status >= 400:
        print("API Error")
    else:
        print("API Successful")

    print("Status Code:", status)
    print("Response Time:", response_time, "seconds")


analyze_response(response)
