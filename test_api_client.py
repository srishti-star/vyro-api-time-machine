
from api_client import make_request


def test_valid_api_request():
    result = make_request(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    assert result["status_code"] == 200
    assert result["error"] is None
    assert result["data"] is not None
    assert result["response_time_ms"] >= 0


def test_invalid_api_endpoint():
    result = make_request(
        "https://jsonplaceholder.typicode.com/invalidendpoint123"
    )

    assert result["status_code"] == 404
    assert result["error"] == "HTTP Error: 404"
    assert result["response_time_ms"] >= 0


def test_invalid_domain():
    result = make_request(
        "https://this-domain-definitely-does-not-exist-12345.com"
    )

    assert result["status_code"] is None
    assert result["error"] is not None


def test_response_time_exists():
    result = make_request(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    assert "response_time_ms" in result
    assert isinstance(result["response_time_ms"], (int, float))
