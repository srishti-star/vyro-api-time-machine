
import urllib.request
import urllib.error
import json


def make_request(url, timeout=10):

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "VYRO-API-Time-Machine"}
        )

        with urllib.request.urlopen(request, timeout=timeout) as response:

            raw_data = response.read().decode("utf-8")

            try:
                data = json.loads(raw_data)
            except json.JSONDecodeError:
                data = raw_data

            return {
                "status_code": response.status,
                "data": data,
                "error": None
            }

    except urllib.error.HTTPError as error:

        return {
            "status_code": error.code,
            "data": None,
            "error": f"HTTP Error: {error.code}"
        }

    except urllib.error.URLError as error:

        return {
            "status_code": None,
            "data": None,
            "error": f"Connection Error: {error.reason}"
        }

    except TimeoutError:

        return {
            "status_code": None,
            "data": None,
            "error": "Request timed out"
        }
