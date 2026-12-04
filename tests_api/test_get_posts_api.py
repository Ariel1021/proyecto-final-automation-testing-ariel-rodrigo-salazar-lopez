import pytest

from utils.api_utils import api_get, validate_api_response

@pytest.mark.api
def test_obtener_publicacion(post_url):
    response = api_get(post_url(1))

    datos = validate_api_response(
        response,
        expected_status=200,
        expected_fields={"userId", "id", "title", "body"},
        max_time=5
    )

    assert datos["id"] == 1

@pytest.mark.api
def test_endpoint_inexistente(invalid_url):
    response = api_get(invalid_url)

    validate_api_response(
        response,
        expected_status=404
    )
