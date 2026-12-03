import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def posts_url():
    return f"{BASE_URL}/posts"


@pytest.fixture(scope="session")
def post_url(posts_url):
    return lambda post_id: f"{posts_url}/{post_id}"


@pytest.fixture(scope="session")
def invalid_url():
    return f"{BASE_URL}/endpoint_inexistente"