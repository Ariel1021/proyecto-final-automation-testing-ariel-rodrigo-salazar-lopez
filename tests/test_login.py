import pytest

from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import logger

pytestmark = pytest.mark.ui


def test_01_login_completo_exitoso(driver):

    logger.info("Iniciando test: login completo exitoso")

    login_page = LoginPage(driver)

    logger.info("Abriendo página de login")
    login_page.abrir()

    logger.info("Ingresando credenciales y enviando formulario")
    login_page.login_completo("standard_user", "secret_sauce")

    logger.info("Verificando redirección al inventario")
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    assert "/inventory.html" in driver.current_url, (
        "ERROR: No se redirigió a /inventory.html"
    )

    logger.info("Login completo exitoso")


def test_02_login_exitoso(driver):

    logger.info("Iniciando test: login exitoso")

    login_page = LoginPage(driver)

    logger.info("Abriendo página de login")
    login_page.abrir()

    logger.info("Completando usuario")
    login_page.completar_usuario("standard_user")

    logger.info("Completando contraseña")
    login_page.completar_clave("secret_sauce")

    logger.info("Enviando formulario")
    login_page.hacer_clic_login()

    logger.info("Verificando redirección al inventario")
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    assert "/inventory.html" in driver.current_url

    logger.info("Login exitoso")


def test_03_login_con_clave_incorrecta(driver):

    logger.info("Iniciando test: login con contraseña incorrecta")

    login_page = LoginPage(driver)

    logger.info("Abriendo página de login")
    login_page.abrir()

    logger.info("Ingresando contraseña incorrecta")
    login_page.login_completo("standard_user", "clave_incorrecta")

    logger.info("Verificando mensaje de error")
    assert login_page.esta_error_visible()
    assert login_page.obtener_mensaje_error() == (
        "Epic sadface: Username and password do not match any user in this service"
    )

    logger.info("Se mostró el error esperado")


def test_04_login_con_campos_vacios(driver):

    logger.info("Iniciando test: login con campos vacíos")

    login_page = LoginPage(driver)

    logger.info("Abriendo página de login")
    login_page.abrir()

    logger.info("Enviando formulario sin completar campos")
    login_page.hacer_clic_login()

    logger.info("Verificando mensaje de error")
    assert login_page.esta_error_visible()
    assert login_page.obtener_mensaje_error() == (
        "Epic sadface: Username is required"
    )

    logger.info("Se mostró el error esperado")


def test_05_login_usuario_bloqueado(driver):

    logger.info("Iniciando test: login con usuario bloqueado")

    login_page = LoginPage(driver)

    logger.info("Abriendo página de login")
    login_page.abrir()

    logger.info("Intentando ingresar con usuario bloqueado")
    login_page.login_completo("locked_out_user", "secret_sauce")

    logger.info("Verificando mensaje de usuario bloqueado")
    assert login_page.esta_error_visible()
    assert login_page.obtener_mensaje_error() == (
        "Epic sadface: Sorry, this user has been locked out."
    )

    logger.info("Se mostró el error esperado")
