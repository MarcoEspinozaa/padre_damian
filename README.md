# Proyecto Modelo Flask CRUD

Este proyecto está pensado como ejemplo de clase. La idea no es solo que funcione, sino que además se pueda leer con calma y entender por qué cada archivo existe.

## Qué enseña este ejemplo

- Cómo crear un proyecto Flask con carpetas separadas.
- Cómo usar `app.py` y `__init__.py`.
- Cómo guardar la conexión a MySQL dentro de `config/`.
- Cómo separar `models`, `controllers`, `templates` y `static`.
- Cómo hacer registro, login, sesión y logout.
- Cómo construir un CRUD completo de tareas.
- Cómo usar `@classmethod`, `@staticmethod` y objetos creados desde filas de MySQL.

## Estructura

```text
proyecto_modelo_flask_crud/
|-- app.py
|-- requirements.txt
|-- esquema.sql
`-- flask_app/
    |-- __init__.py
    |-- config/
    |   `-- mysqlconnection.py
    |-- controllers/
    |   |-- usuarios.py
    |   `-- tareas.py
    |-- models/
    |   |-- usuario.py
    |   `-- tarea.py
    |-- static/
    |   `-- styles.css
    `-- templates/
        |-- base.html
        |-- entrar.html
        |-- dashboard.html
        |-- nueva_tarea.html
        |-- editar_tarea.html
        `-- ver_tarea.html
```

## Pasos para probarlo

1. Crear y activar el entorno virtual.
2. Instalar dependencias con `pip install -r requirements.txt`.
3. Crear la base de datos ejecutando `esquema.sql`.
4. Revisar `flask_app/config/mysqlconnection.py` y cambiar usuario o contraseña si hace falta.
5. Ejecutar `python app.py`.

## Idea pedagógica

Este ejemplo está comentado en lenguaje simple a propósito. La idea es que un alumno pueda leer el código y entender:

- qué hace cada función
- por qué se usa
- qué recibe
- qué devuelve
- y cómo conversa con el resto del proyecto
