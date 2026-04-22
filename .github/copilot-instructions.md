# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/client/test_auth.py::test_async_auth_reads_response_body[asyncio] tests/client/test_auth.py::test_async_auth_reads_response_body[trio] tests/client/test_auth.py::test_sync_auth_reads_response_body tests/models/test_requests.py::test_headers tests/models/test_requests.py::test_json_encoded_data tests/models/test_requests.py::test_request_picklable tests/models/test_responses.py::test_response_json tests/test_content.py::test_json_content[asyncio] tests/test_content.py::test_json_content[trio] tests/test_content.py::test_separators_for_compact_json tests/test_main.py::test_post tests/test_timeouts.py::test_write_timeout[trio] -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
