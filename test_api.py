import pytest
import requests
from jsonschema import ValidationError, validate

CUSTOMER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "email"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"},
    },
}


# 1. Happy path (the slide's test)
def test_get_customer(BASE, auth):
    r = requests.get(f"{BASE}/customers/1", headers=auth, timeout=5)
    assert r.status_code == 200
    assert {"id", "name"} <= r.json().keys()


# 2. Response time
def test_response_time(BASE, auth):
    r = requests.get(f"{BASE}/customers/1", headers=auth, timeout=5)
    assert r.elapsed.total_seconds() < 1, f"too slow: {r.elapsed.total_seconds():.2f}s"


# 3. Body structure and types with a JSON schema
'''
def test_customer_matches_schema(BASE, auth):
    body = requests.get(f"{BASE}/customers/1", headers=auth, timeout=5).json()
    validate(instance=body, schema=CUSTOMER_SCHEMA)
'''

def test_schema_catches_wrong_type(BASE, auth):
    body = requests.get(f"{BASE}/customers/2", headers=auth, timeout=5).json()   # name is a number
    with pytest.raises(ValidationError, match="is not of type 'string'"):
        validate(instance=body, schema=CUSTOMER_SCHEMA)


# 4. Negative cases, one test per row
@pytest.mark.parametrize("path, use_token, expected_status", [
    pytest.param("/customers/999", True,  404, id="unknown-id-404"),
    pytest.param("/customers/abc", True,  400, id="bad-input-400"),
    pytest.param("/customers/1",   False, 401, id="no-token-401"),
])


def test_error_responses(BASE, auth, path, use_token, expected_status):
    headers = auth if use_token else {}
    r = requests.get(f"{BASE}{path}", headers=headers, timeout=5)
    assert r.status_code == expected_status, f"{path}: expected {expected_status}, got {r.status_code}"
    assert "error" in r.json()