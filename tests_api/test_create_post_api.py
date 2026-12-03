import pytest
from faker import Faker

from utils.api_utils import api_post


fake = Faker("es_AR")


@pytest.mark.api
def test_crear_publicacion(posts_url):
    datos = {
        "title": fake.sentence(),
        "body": fake.text(),
        "userId": 1
    }

    response = api_post(posts_url, datos)

    assert response.status_code == 201
    assert "application/json" in response.headers["Content-Type"]

    respuesta = response.json()

    assert isinstance(respuesta, dict)
    assert {"id", "title", "body", "userId"} <= respuesta.keys()

    assert isinstance(respuesta["id"], int)
    assert respuesta["title"] == datos["title"]
    assert respuesta["body"] == datos["body"]
    assert respuesta["userId"] == datos["userId"]