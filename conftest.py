import pytest
import time
import pathlib
import re
import base64

import pytest_html

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from utils.logger import logger, log_session_start, log_session_end


# Carpeta para almacenar las capturas
target = pathlib.Path("reports/screens")
target.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="function")
def driver(request):
    """Proporciona un WebDriver configurado con logging."""

    test_name = request.node.name
    logger.info("Iniciando test: %s", test_name)
    logger.info("Configurando WebDriver...")

    chrome_options = Options()
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }

    chrome_options.add_experimental_option("prefs", prefs)

    service = Service()
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(1)

    logger.info("WebDriver configurado correctamente")

    try:
        yield driver
    finally:
        logger.info("Cerrando WebDriver del test: %s", test_name)
        time.sleep(1)
        driver.quit()
        logger.info("WebDriver cerrado correctamente")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura la pantalla cuando falla un test UI y la adjunta al reporte."""

    outcome = yield
    report = outcome.get_result()

    # Registrar la URL al finalizar la ejecución del test
    if report.when == "call":
        driver = item.funcargs.get("driver")

        if driver is not None:
            report.page_url = driver.current_url

    # Capturar solamente fallos durante la ejecución del test
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        # Los tests API no utilizan WebDriver
        if driver is None:
            return

        try:
            # Generar nombre descriptivo y seguro
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            test_name = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                item.nodeid
            )

            file_name = target / f"{timestamp}_{test_name}.png"

            # Guardar captura
            captura = driver.save_screenshot(str(file_name))

            if captura:
                logger.error("Captura guardada: %s", file_name)

                # Convertir imagen a Base64
                imagen_base64 = base64.b64encode(file_name.read_bytes()).decode("utf-8")

                # Adjuntar captura al reporte HTML
                extras = getattr(report, "extras", [])
                extras.append(
                    pytest_html.extras.png(
                        imagen_base64,
                        name="Captura de error"
                    )
                )
                report.extras = extras

        except Exception as e:
            logger.error("Error al capturar pantalla: %s", e)


def pytest_html_report_title(report):
    """Personaliza el título del reporte HTML."""
    report.title = "TalentoLab - Reporte de Testing"


def pytest_sessionstart(session):
    """Registra el inicio de la sesión de testing."""
    log_session_start()


def pytest_sessionfinish(session, exitstatus):
    """Registra el final de la sesión de testing."""
    log_session_end()
    logger.info("Código de salida de Pytest: %s", exitstatus)

def pytest_html_results_table_header(cells):
    """Agrega una columna URL al reporte."""
    cells.insert(3, "URL")


def pytest_html_results_table_row(report, cells):
    """Muestra la URL correspondiente a cada test."""
    cells.insert(3, getattr(report, "page_url", "-"))

def pytest_html_results_summary(prefix, summary, postfix, session):
    """Agrega una descripción al reporte HTML."""
    prefix.append(
        "<p>Suite de automatización UI y API. "
        "Incluye validaciones funcionales, logging "
        "y capturas de pantalla ante fallos.</p>"
    )