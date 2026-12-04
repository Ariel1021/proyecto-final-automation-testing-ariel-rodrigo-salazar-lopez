import pytest
from faker import Faker
from pages.registro_page import RegistroPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import logger

pytestmark = pytest.mark.ui

def test_registro_usuario_aleatorio(driver):
    """Test que usa Faker para generar datos aleatorios."""

    logger.info("Iniciando test: registro con usuario aleatorio")

    fake = Faker("es_ES")

    # Generar datos únicos para cada ejecución
    email = fake.email()
    logger.info("Email generado: %s", email)

    # Usar los datos en el test
    registro_page = RegistroPage(driver)
    registro_page.abrir()
    registro_page.completar_email(email)
    registro_page.enviar()

    # Verificar que la URL cambió (indicando que se procesó el form)
    WebDriverWait(driver, 10).until(
        EC.url_contains("email_sent")
    )

    assert "email_sent" in driver.current_url, (
        "No se procesó el formulario correctamente"
    )

    logger.info("Formulario procesado correctamente")

    # Verificar que apareció el mensaje
    mensaje = registro_page.obtener_mensaje()

    logger.info("Mensaje recibido: %s", mensaje)

    assert "sent" in mensaje.lower(), (
        f"No se encontró confirmación en: {mensaje}"
    )

    logger.info("Registro con usuario aleatorio completado correctamente")


@pytest.mark.parametrize(
    "locale",
    ["es_ES", "es_AR", "es_MX", "en_US"]
)
def test_emails_diferentes_locales(driver, locale):
    """Test que genera emails con diferentes configuraciones regionales."""

    logger.info(
        "Iniciando test: generación de email con locale %s",
        locale
    )

    fake = Faker(locale)

    email = fake.email()
    nombre = fake.name()

    logger.info("Nombre generado: %s", nombre)
    logger.info("Email generado: %s", email)

    registro_page = RegistroPage(driver)
    registro_page.abrir()
    registro_page.completar_email(email)
    registro_page.enviar()

    # Verificar que se procesó el formulario
    assert "email_sent" in driver.current_url, (
        f"Formulario no procesado para locale {locale}"
    )

    logger.info(
        "Formulario procesado correctamente para locale %s",
        locale
    )
