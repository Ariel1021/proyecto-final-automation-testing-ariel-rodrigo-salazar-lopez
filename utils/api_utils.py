import requests

TIMEOUT = 5


def api_get(url):
    return requests.get(url, timeout=TIMEOUT)


def api_post(url, datos):
    return requests.post(url, json=datos, timeout=TIMEOUT)


def api_patch(url, datos):
    return requests.patch(url, json=datos, timeout=TIMEOUT)


def api_delete(url):
    return requests.delete(url, timeout=TIMEOUT)

def validate_api_response(
    response,
    expected_status,
    expected_fields=None,
    max_time=None
):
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

    return datos