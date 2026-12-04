
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_csv_login
from utils.logger import logger


pytestmark = pytest.mark.ui


# Cargar datos del CSV
CASOS_LOGIN = leer_csv_login("datos/login.csv")


@pytest.mark.parametrize(
    "usuario, clave, debe_funcionar, descripcion",
    CASOS_LOGIN
)
def test_login_desde_csv(
    driver,
    usuario,
    clave,
    descripcion,
    debe_funcionar
):
    """
    Test parametrizado que verifica el login con datos del CSV.
    """

    logger.info(
        "Iniciando test de login desde CSV: %s",
        descripcion
    )
    logger.info(
        "Resultado esperado: %s",
        "Exitoso" if debe_funcionar else "Fallido"
    )

    # Paso 1: Abrir página de login
    login = LoginPage(driver)
    login.abrir()

    # Paso 2: Completar credenciales
    logger.info("Completando formulario de login")
    login.completar_usuario(usuario)
    login.completar_clave(clave)
    login.hacer_clic_login()

    # Paso 3: Verificar resultado esperado
    if debe_funcionar:
        assert "inventory.html" in driver.current_url, (
            "No se redirigió al inventario con las credenciales esperadas"
        )

        inventory_page = InventoryPage(driver)
        titulo = inventory_page.obtener_titulo()

        assert titulo == "Products", (
            f"Título incorrecto: {titulo}"
        )

        logger.info("Login exitoso: llegó al inventario")
    else:
        assert login.esta_error_visible(), (
            "No se mostró el mensaje de error para el usuario"
        )

        mensaje_error = login.obtener_mensaje_error()

        assert len(mensaje_error) > 0, (
            "El mensaje de error está vacío"
        )

        logger.info(
            "Login fallido correctamente. Mensaje: %s",
            mensaje_error
        )


@pytest.mark.smoke
def test_login_usuario_valido_smoke(driver):
    """
    Test de smoke para verificar que al menos un login funciona.
    """

    logger.info("Iniciando test smoke de login")

    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login_completo("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url, (
        "No se pudo iniciar sesión con el usuario válido"
    )

    logger.info("Test smoke de login completado correctamente")
