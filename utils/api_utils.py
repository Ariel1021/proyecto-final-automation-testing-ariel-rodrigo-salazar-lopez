import requests

from utils.logger import logger

TIMEOUT = 5


def api_get(url):
    logger.info("Ejecutando GET: %s", url)
    response = requests.get(url, timeout=TIMEOUT)
    logger.info(
        "Respuesta GET - Status: %s - Tiempo: %.3fs",
        response.status_code,
        response.elapsed.total_seconds()
    )
    return response


def api_post(url, datos):
    logger.info("Ejecutando POST: %s", url)
    response = requests.post(url, json=datos, timeout=TIMEOUT)
    logger.info(
        "Respuesta POST - Status: %s - Tiempo: %.3fs",
        response.status_code,
        response.elapsed.total_seconds()
    )
    return response


def api_patch(url, datos):
    logger.info("Ejecutando PATCH: %s", url)
    response = requests.patch(url, json=datos, timeout=TIMEOUT)
    logger.info(
        "Respuesta PATCH - Status: %s - Tiempo: %.3fs",
        response.status_code,
        response.elapsed.total_seconds()
    )
    return response


def api_delete(url):
    logger.info("Ejecutando DELETE: %s", url)
    response = requests.delete(url, timeout=TIMEOUT)
    logger.info(
        "Respuesta DELETE - Status: %s - Tiempo: %.3fs",
        response.status_code,
        response.elapsed.total_seconds()
    )
    return response


def validate_api_response(
    response,
    expected_status,
    expected_fields=None,
    max_time=None
):
    logger.info(
        "Validando respuesta API. Status esperado: %s, recibido: %s",
        expected_status,
        response.status_code
    )

    # Validar código de estado
    assert response.status_code == expected_status, (
        f"Status esperado: {expected_status}. "
        f"Recibido: {response.status_code}"
    )

    # Validar tipo de contenido
    content_type = response.headers.get("Content-Type", "")
    assert "application/json" in content_type.lower(), (
        f"Se esperaba JSON, pero se recibió: {content_type}"
    )

    # Obtener y validar JSON
    datos = response.json()

    if expected_fields is not None:
        assert isinstance(datos, dict), (
            "Se esperaba un objeto JSON"
        )

        assert set(expected_fields).issubset(datos.keys()), (
            f"Faltan campos. Esperados: {expected_fields}. "
            f"Recibidos: {list(datos.keys())}"
        )

    # Validar tiempo de respuesta, si se especificó
    if max_time is not None:
        tiempo = response.elapsed.total_seconds()

        assert tiempo <= max_time, (
            f"Tiempo de respuesta excedido: "
            f"{tiempo:.3f}s (máximo: {max_time}s)"
        )

    logger.info("Validación de respuesta API completada correctamente")

    return datos