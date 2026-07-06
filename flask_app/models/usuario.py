from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$")
# Esta expresión regular revisa si el correo tiene formato razonable.
# No significa que el correo exista de verdad, solo que está bien escrito.


class Usuario:
    # Una clase es como un molde.
    # El molde "Usuario" nos sirve para crear objetos usuario.
    # Cada objeto representa una fila real de la tabla usuarios.

    db = "repaso_flask_crud"
    # Esto es un atributo de clase.
    # Pertenece a la clase completa, no a un usuario específico.
    # Lo usamos porque todos los métodos de este modelo ocupan la misma base de datos.

    def __init__(self, data):
        # __init__ se ejecuta cuando creamos un objeto.
        # "data" normalmente es un diccionario que viene desde MySQL.
        self.id = data["id"]
        self.nombre = data["nombre"]
        self.apellido = data["apellido"]
        self.email = data["email"]
        self.contrasena = data["contrasena"]
        self.created_at = data.get("created_at")
        self.updated_at = data.get("updated_at")
        # Cuando hacemos esto, dejamos de trabajar con una fila "cruda"
        # y pasamos a trabajar con un objeto más cómodo de entender.

    @classmethod
    def guardar(cls, data):
        # Un método de clase usa "cls" porque trabaja con la clase completa.
        # Esto sirve mucho cuando el método necesita usar cls.db
        # o devolver objetos de la misma clase.
        query = """
            INSERT INTO usuarios (nombre, apellido, email, contrasena)
            VALUES (%(nombre)s, %(apellido)s, %(email)s, %(contrasena)s);
        """
        return connectToMySQL(cls.db).query_db(query, data)

    @classmethod
    def obtener_por_email(cls, data):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        resultado = connectToMySQL(cls.db).query_db(query, data)

        if not resultado:
            return False
            # Si no hay resultados, devolvemos False para que el controlador sepa que no existe.

        return cls(resultado[0])
        # Aquí convertimos la primera fila encontrada en un objeto Usuario.

    @classmethod
    def obtener_por_id(cls, data):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        resultado = connectToMySQL(cls.db).query_db(query, data)

        if not resultado:
            return False

        return cls(resultado[0])

    @staticmethod
    def validar_registro(formulario):
        # Un método estático no necesita "self" ni "cls".
        # Se usa cuando la lógica no depende de un objeto en particular,
        # pero sí tiene sentido que viva dentro de esta clase.
        es_valido = True

        if len(formulario["nombre"].strip()) < 2:
            flash("El nombre debe tener al menos 2 caracteres.", "registro")
            es_valido = False

        if len(formulario["apellido"].strip()) < 2:
            flash("El apellido debe tener al menos 2 caracteres.", "registro")
            es_valido = False

        if not EMAIL_REGEX.match(formulario["email"]):
            flash("El correo no tiene un formato válido.", "registro")
            es_valido = False

        usuario_existente = Usuario.obtener_por_email({"email": formulario["email"]})
        if usuario_existente:
            flash("Ese correo ya está registrado.", "registro")
            es_valido = False

        if len(formulario["contrasena"]) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "registro")
            es_valido = False

        if formulario["contrasena"] != formulario["confirmar_contrasena"]:
            flash("Las contraseñas no coinciden.", "registro")
            es_valido = False

        return es_valido
