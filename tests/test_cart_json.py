import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_json_productos
from utils.logger import logger


pytestmark = pytest.mark.ui


# Cargar productos desde JSON
PRODUCTOS = leer_json_productos("datos/productos.json")


@pytest.fixture
def usuario_logueado(driver):
    """
    Fixture que realiza login antes de cada test de carrito.
    """
    logger.info("Iniciando sesión para tests de carrito con JSON")

    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login_completo("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url, (
        "ERROR: No se pudo iniciar sesión correctamente"
    )

    logger.info("Inicio de sesión exitoso")

    return InventoryPage(driver)


@pytest.mark.parametrize(
    "nombre_producto",
    [producto["nombre"] for producto in PRODUCTOS]
)
def test_agregar_producto_desde_json(usuario_logueado, nombre_producto):
    """
    Test que agrega cada producto del JSON al carrito.
    """
    logger.info(
        "Iniciando test: agregar producto desde JSON - %s",
        nombre_producto
    )

    inventory_page = usuario_logueado

    contador_inicial = inventory_page.obtener_contador_carrito()
    logger.info("Contador inicial: %s", contador_inicial)

    inventory_page.agregar_producto_por_nombre(nombre_producto)

    contador_final = inventory_page.obtener_contador_carrito()
    logger.info("Contador final: %s", contador_final)

    assert contador_final == contador_inicial + 1, (
        f"El contador no se incrementó correctamente para {nombre_producto}"
    )

    logger.info(
        "Validación correcta: producto agregado - %s",
        nombre_producto
    )


def test_agregar_todos_los_productos(usuario_logueado):
    """
    Test que agrega todos los productos de una vez.
    """
    logger.info("Iniciando test: agregar todos los productos desde JSON")

    inventory_page = usuario_logueado
    productos = leer_json_productos("datos/productos.json")

    logger.info("Cantidad de productos a agregar: %s", len(productos))

    contador_inicial = inventory_page.obtener_contador_carrito()

    for i, producto in enumerate(productos, 1):
        nombre_producto = producto["nombre"]

        logger.info(
            "Agregando producto %s/%s: %s",
            i,
            len(productos),
            nombre_producto
        )

        inventory_page.agregar_producto_por_nombre(nombre_producto)
        contador_actual = inventory_page.obtener_contador_carrito()

        assert contador_actual == contador_inicial + i, (
            f"Contador incorrecto después de agregar {nombre_producto}"
        )

    logger.info(
        "Validación correcta: todos los productos agregados. Total: %s",
        contador_actual
    )


@pytest.mark.smoke
def test_carrito_smoke(usuario_logueado):
    """
    Test de smoke que verifica funcionalidad básica del carrito.
    """
    logger.info("Iniciando test smoke del carrito")

    inventory_page = usuario_logueado

    inventory_page.agregar_primer_producto()

    contador = inventory_page.obtener_contador_carrito()

    assert contador == 1, (
        f"Se esperaba 1 producto en el carrito, se obtuvo {contador}"
    )

    logger.info("Validación correcta: test smoke del carrito")