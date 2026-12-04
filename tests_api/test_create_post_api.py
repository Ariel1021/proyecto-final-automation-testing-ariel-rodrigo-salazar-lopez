import pytest
from faker import Faker

from utils.api_utils import api_post, validate_api_response


fake = Faker("es_AR")


@pytest.mark.api
def test_crear_publicacion(posts_url):
    datos = {
        "title": fake.sentence(),
        "body": fake.text(),
        "userId": 1
    }

    response = api_post(posts_url, datos)

    respuesta = validate_api_response(
        response,
        expected_status=201,
        expected_fields={"id", "title", "body", "userId"},
        max_time=5
    )

    assert isinstance(respuesta["id"], int)
    assert respuesta["title"] == datos["title"]
    assert respuesta["body"] == datos["body"]
    assert respuesta["userId"] == datos["userId"]