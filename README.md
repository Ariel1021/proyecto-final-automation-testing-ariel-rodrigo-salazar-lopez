# Framework de Automatización QA

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un framework de automatización de pruebas funcionales utilizando Python, Pytest y Selenium WebDriver.

El objetivo es automatizar y validar distintos escenarios de prueba sobre aplicaciones web y servicios API, aplicando buenas prácticas de programación, reutilización de código y mantenimiento de pruebas.

La automatización de interfaz de usuario (UI) se realiza principalmente sobre [SauceDemo](https://www.saucedemo.com/). También se utiliza [The Internet - Herokuapp](https://the-internet.herokuapp.com/) para probar formularios y distintos escenarios de validación.

El proyecto contempla además pruebas automatizadas de API utilizando Requests y JSONPlaceholder.

## 2. Tecnologías utilizadas

- **Python**
- **Pytest** 
- **Selenium WebDriver**
- **Requests**
- **Faker** 
- **Pytest-HTML** 
- **Google Chrome** 
- **Git y GitHub** 

## 3. Requisitos previos

Para ejecutar el proyecto se necesita:

- Python 3 instalado.
- Google Chrome instalado.
- Git instalado.
- Un entorno virtual de Python.

Selenium Manager permite gestionar automáticamente el controlador del navegador en versiones modernas de Selenium.

## 4. Instalación y configuración

### Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
```

Ingresar al directorio del proyecto:

```bash
cd proyecto-final-automation-testing-ariel-rodrigo-salazar-lopez
```

### Crear y activar el entorno virtual

En Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

En Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

## 5. Ejecución de las pruebas

Para ejecutar todas las pruebas:

```bash
pytest -v
```

Para ejecutar únicamente las pruebas de interfaz de usuario:

```bash
pytest -m ui
```

Para ejecutar únicamente las pruebas de API:

```bash
pytest -m api
```

Para ejecutar las pruebas marcadas como smoke:

```bash
pytest -m smoke
```

Para ejecutar las pruebas marcadas como E2E:

```bash
pytest -m e2e
```

Para ejecutar un archivo específico:

```bash
pytest tests/test_login.py -v
```

### Generación de reportes HTML

La configuración de Pytest genera automáticamente un reporte HTML en:

```text
reports/report.html
```

También es posible indicar una ubicación diferente:

```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

El reporte permite consultar los resultados de la ejecución, incluyendo el estado de las pruebas, su duración y las capturas de pantalla asociadas a los fallos de las pruebas UI.

## 6. Pruebas de interfaz de usuario (UI)

Las pruebas de interfaz de usuario cubren distintos escenarios funcionales.

### Inicio de sesión

- Inicio de sesión exitoso con credenciales válidas.
- Inicio de sesión con contraseña incorrecta.
- Intento de inicio de sesión con campos vacíos.
- Intento de inicio de sesión con un usuario bloqueado.
- Validación de distintos usuarios y credenciales mediante datos externos en formato CSV.

### Inventario de productos

- Verificación del título de la página y de la sección.
- Comprobación de la visibilidad de los productos.
- Validación de nombres y precios.
- Verificación de elementos principales de la interfaz.

### Carrito de compras

- Agregar productos al carrito.
- Verificar el cambio de estado del botón de agregado.
- Comprobar el contador de productos.
- Validar la navegación hacia el carrito.
- Comprobar que los productos agregados aparezcan correctamente.
- Utilizar datos externos en formato JSON para seleccionar productos y realizar pruebas.

### Generación de datos

Se utiliza Faker para generar información de prueba dinámica, incluyendo direcciones de correo electrónico con distintas configuraciones regionales.

## 7. Pruebas de API

Se implementan pruebas automatizadas sobre la API de [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

Los escenarios contemplados incluyen:

- **GET:** obtener publicaciones existentes y validar respuestas de endpoints inexistentes.
- **POST:** crear publicaciones utilizando datos generados dinámicamente.
- **DELETE:** eliminar publicaciones y validar la respuesta del servicio.
- **Ciclo de vida:** realizar una secuencia de creación, modificación parcial (PATCH) y eliminación de una publicación.

Se utiliza una serie de funciones auxiliares para centralizar las solicitudes HTTP y las validaciones de las respuestas, incluyendo códigos de estado, estructura JSON y tiempos de respuesta.

## 8. Datos de prueba

El framework utiliza archivos externos para separar los datos de prueba de la lógica de automatización.

- **login.csv:** contiene usuarios, contraseñas, resultados esperados y descripciones de los escenarios de inicio de sesión.
- **productos.json:** contiene información de los productos utilizados en las pruebas del carrito.

La lectura y el procesamiento de estos archivos se centralizan en `utils/datos.py`.

Además, Faker permite generar datos dinámicos para distintos escenarios de prueba.

## 9. Estructura del proyecto

```text
proyecto-final-automation-testing/
│
├── conftest.py
│
├── datos/
│   ├── login.csv
│   └── productos.json
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── registro_page.py
│
├── tests/
│   ├── __init__.py
│   ├── test_login.py
│   ├── test_login_csv.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_cart_json.py
│   └── test_registro_faker.py
│
├── tests_api/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_create_post_api.py
│   ├── test_delete_post_api.py
│   ├── test_get_posts_api.py
│   └── test_post_lifecycle.py
│
├── utils/
│   ├── __init__.py
│   ├── api_utils.py
│   ├── datos.py
│   ├── helpers.py
│   └── logger.py
│
├── reports/
│   ├── assets/
│   │   └── style.css
│   ├── screens/
│   └── report.html
│
├── pytest.ini
├── requirements.txt
└── README.md
```

### Descripción de los directorios y archivos

- **pages/**: contiene las clases Page Object, responsables de representar las páginas web y encapsular sus interacciones.
- **tests/**: contiene las pruebas automatizadas de interfaz de usuario.
- **tests_api/**: contiene las pruebas automatizadas de servicios API y sus fixtures específicos.
- **datos/**: almacena los datos externos utilizados en las pruebas, en formatos CSV y JSON.
- **utils/**: contiene funciones auxiliares, lectura de datos, herramientas para solicitudes API y configuración del logging.
- **reports/**: almacena los reportes HTML y las capturas de pantalla generadas durante las ejecuciones.
- **conftest.py**: configura los fixtures generales de Pytest, incluyendo la inicialización y finalización del WebDriver y la captura de screenshots ante fallos.
- **pytest.ini**: contiene la configuración de Pytest y los marcadores personalizados.
- **requirements.txt**: define las dependencias necesarias para ejecutar el proyecto.

## 10. Sitios y servicios utilizados para las pruebas

- [SauceDemo](https://www.saucedemo.com/)
- [The Internet - Herokuapp](https://the-internet.herokuapp.com/)
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/)