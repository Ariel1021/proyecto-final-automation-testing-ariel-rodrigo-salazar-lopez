import pytest

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import iniciar_sesion
from utils.logger import logger


pytestmark = pytest.mark.ui


def test_01_verificar_contador_carrito(driver):
    logger.info("Iniciando test: verificar contador del carrito")

    inventory_page = iniciar_sesion(driver)

    logger.info("Agregando primer producto al carrito")
    inventory_page.agregar_primer_producto()
    inventory_page.esperar_contador_carrito()

    contador = inventory_page.obtener_contador_carrito()

    assert contador == 1, (
        f"ERROR: Se esperaba 1, se obtuvo {contador}"
    )

    logger.info("Validación correcta: contador del carrito = 1")


def test_02_anadir_producto_al_carrito(driver):
    logger.info("Iniciando test: añadir producto al carrito")

    inventory_page = iniciar_sesion(driver)

    inventory_page.agregar_primer_producto()
    texto_boton = inventory_page.obtener_texto_boton_primer_producto()

    assert texto_boton == "Remove", (
        f'ERROR: Se esperaba "Remove", se obtuvo "{texto_boton}"'
    )

    logger.info("Validación correcta: el botón cambió a Remove")


def test_03_navegar_carrito(driver):
    logger.info("Iniciando test: navegar al carrito")

    inventory_page = iniciar_sesion(driver)

    inventory_page.ir_al_carrito()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/cart.html")
    )

    assert "/cart.html" in driver.current_url, (
        "ERROR: No se redirigió a /cart.html"
    )

    logger.info("Validación correcta: navegación al carrito")


def test_04_comprobar_producto_en_el_carrito(driver):
    logger.info("Iniciando test: comprobar producto en el carrito")

    inventory_page = iniciar_sesion(driver)

    productos = inventory_page.obtener_productos()
    producto_seleccionado = inventory_page.obtener_nombre_producto(
        productos[0]
    )

    logger.info("Producto seleccionado: %s", producto_seleccionado)

    inventory_page.agregar_primer_producto()
    cart_page = inventory_page.ir_al_carrito()

    nombres_carrito = cart_page.obtener_nombres_productos()

    assert producto_seleccionado in nombres_carrito, (
        f"ERROR: El producto '{producto_seleccionado}' "
        f"no aparece en el carrito: {nombres_carrito}"
    )

    logger.info(
        "Validación correcta: %s aparece en el carrito",
        producto_seleccionado
    )