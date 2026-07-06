from flask import Flask
# Flask es la clase principal del framework.
# Piensa en esto como la "aplicación web" propiamente tal.

app = Flask(__name__)
# Aquí estamos creando la aplicación.
# __name__ le dice a Flask dónde está parado este paquete,
# para que pueda ubicar bien las carpetas templates y static.

app.secret_key = "clave_super_secreta_para_la_clase"
# Esta clave ayuda a Flask a proteger la sesión.
# Dicho simple: sin esto, trabajar con session sería mala idea.
# En un proyecto serio, esta clave debería venir desde variables de entorno.

from flask_app.controllers import usuarios, tareas
# Este import parece raro al principio, pero cumple un papel clave.
# Cuando se importan estos archivos, Flask "descubre" las rutas que viven ahí.
# Si quitas esta línea, la app levanta, pero varias rutas no existirían.
