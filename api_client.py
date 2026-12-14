
import urllib.request
import urllib.error
import json
import time


def make_request(url, timeout=10):
    start_time = time.perf_counter()

    try:
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "VYRO-API-Time-Machine"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=timeout
        ) as response:

            raw_data = response.read().decode("utf-8")

            try:
                data = json.loads(raw_data)
            except json.JSONDecodeError:
                data = raw_data

            response_time = round(
                (time.perf_counter() - start_time) * 1000,
                2
            )

            return {
                "status_code": response.status,
                "data": data,
                "response_time_ms": response_time,
                "error": None
            }

    except urllib.error.HTTPError as error:

        response_time = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        try:
            raw_data = error.read().decode("utf-8")
            try:
                data = json.loads(raw_data)
            except json.JSONDecodeError:
                data = raw_data
        except Exception:
            data = None

        return {
            "status_code": error.code,
            "data": data,
            "response_time_ms": response_time,
            "error": f"HTTP Error: {error.code}"
        }

    except urllib.error.URLError as error:

        response_time = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        return {
            "status_code": None,
            "data": None,
            "response_time_ms": response_time,
            "error": f"Connection Error: {error.reason}"
        }

    except TimeoutError:

        response_time = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        return {
            "status_code": None,
            "data": None,
            "response_time_ms": response_time,
            "error": "Request timed out"
        }

    except Exception as error:

        response_time = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        return {
            "status_code": None,
            "data": None,
            "response_time_ms": response_time,
            "error": f"Unexpected error: {error}"
        }
