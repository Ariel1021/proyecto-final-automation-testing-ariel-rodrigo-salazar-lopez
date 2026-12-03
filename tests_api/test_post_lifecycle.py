import pytest
from faker import Faker

from utils.api_utils import (
    api_post,
    api_patch,
    api_delete,
    validate_api_response
)


fake = Faker("es_AR")


@pytest.mark.api
@pytest.mark.e2e
def test_ciclo_vida_publicacion(posts_url, post_url):
    # 1. Crear publicación
    datos = {
        "title": fake.sentence(),
        "body": fake.text(),
        "userId": 1
    }

    response_post = api_post(posts_url, datos)

    publicacion = validate_api_response(
        response_post,
        expected_status=201,
        expected_fields={"id", "title", "body", "userId"},
        max_time=5
    )

    assert publicacion["title"] == datos["title"]
    assert publicacion["body"] == datos["body"]
    assert publicacion["userId"] == datos["userId"]

    post_id = publicacion["id"]

    # 2. Modificar parcialmente la publicación
    nuevo_titulo = "Título actualizado por QA"

    response_patch = api_patch(
        post_url(post_id),
        {"title": nuevo_titulo}
    )

    publicacion_actualizada = validate_api_response(
        response_patch,
        expected_status=200,
        expected_fields={"title"},
        max_time=5
    )

    assert publicacion_actualizada["title"] == nuevo_titulo

    # 3. Eliminar publicación
    response_delete = api_delete(post_url(post_id))

    respuesta_delete = validate_api_response(
        response_delete,
        expected_status=200,
        max_time=5
    )

    assert respuesta_delete == {}