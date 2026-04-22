import httpx


def test_json_body_uses_compact_encoding():
    """
    Verify that JSON request bodies use compact encoding (no extra whitespace)
    to minimize payload size, consistent with standard HTTP client behavior.
    """
    request = httpx.Request("POST", "https://example.com", json={"test": 123})
    assert request.content == b'{"test":123}'
