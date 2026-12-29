import pytest
import requests

base_url = 'https://jsonplaceholder.typicode.com/'

@pytest.mark.parametrize("endpoints", ["/posts", "/comments","/users"])
def test_getrequest_status_code(endpoints):
    response = requests.get(base_url+endpoints)
    assert response.status_code == 200, "Failed to retrieve data from {endpoints}. status code:{response.status_code}"

# assert the response json is correct

@pytest.mark.parametrize("endpoints", ["/posts/1", "/comments/1","/users/1"])
def test_getrequest_responsejson(endpoints):
    response = requests.get(base_url+endpoints)
    #assert the response has a valid json or not
    assert response.headers["content-type"] == "application/json; charset=utf-8", "Response is not a valid Json"
     #assert the response body is not empty
    assert response.json(), f"Failed to retrive data from {endpoints}. Response content type is empty"

#assert the response time with the get request.
@pytest.mark.parametrize("endpoints", ["/posts", "/comments","/users"])
def test_getrequest_responsetime(endpoints):
    response = requests.get(base_url+endpoints)
    response_time = response.elapsed.total_seconds()
#assert the response time is with in acceptable limits (eg: less than 2 seconds)
    assert response_time < 2 , f"Response time for {endpoints} is too high: {response_time}"
