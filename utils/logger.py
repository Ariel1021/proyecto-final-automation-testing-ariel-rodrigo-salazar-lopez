import logging
import pathlib
from datetime import datetime

# Crear carpeta de logs si no existe
log_dir = pathlib.Path("logs")
log_dir.mkdir(exist_ok=True)

# Configuración del logger
logging.basicConfig(
    filename=log_dir / "suite.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    datefmt="%H:%M:%S",
    filemode="a"
)

# Logger específico del proyecto
logger = logging.getLogger("talentolab")

# Mostrar logs también en consola
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

console_formatter = logging.Formatter(
    "%(asctime)s [%(levelname)s] %(message)s",
    "%H:%M:%S"
)

console_handler.setFormatter(console_formatter)
logger.addHandler(console_handler)


def log_session_start():
    logger.info("=" * 50)
    logger.info(
        "NUEVA SESIÓN DE TESTING - %s",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    logger.info("=" * 50)


def log_session_end():
    logger.info("=" * 50)
    logger.info("FIN DE SESIÓN DE TESTING")
    logger.info("=" * 50)