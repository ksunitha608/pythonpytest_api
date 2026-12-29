import os
import pytest
from fake_api import start


@pytest.fixture(scope="session")
def BASE():
    """Base URL from an environment variable; if it is not set, start the local fake API."""
    if os.environ.get("BASE_URL"):
        yield os.environ["BASE_URL"]
        return
    server = start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(scope="session")
def auth():
    token = os.environ.get("API_TOKEN", "secret-token")       # never hard-code real tokens
    return {"Authorization": f"Bearer {token}"}
