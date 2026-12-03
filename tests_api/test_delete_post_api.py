import pytest

from utils.api_utils import api_delete, validate_api_response


@pytest.mark.api
def test_eliminar_publicacion(post_url):
    response = api_delete(post_url(1))

    respuesta = validate_api_response(
        response,
        expected_status=200,
        max_time=5
    )

    assert respuesta == {}