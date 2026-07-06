from datetime import datetime

from flask import flash

from flask_app.config.mysqlconnection import connectToMySQL


class Tarea:
    # Este modelo representa la tabla tareas.
    # Igual que con Usuario, cada objeto Tarea representa una fila de la base de datos.

    db = "repaso_flask_crud"

    def __init__(self, data):
        self.id = data["id"]
        self.titulo = data["titulo"]
        self.descripcion = data["descripcion"]
        self.fecha_entrega = data["fecha_entrega"]
        self.estado = data["estado"]
        self.usuario_id = data["usuario_id"]
        self.created_at = data.get("created_at")
        self.updated_at = data.get("updated_at")

        self.creador_nombre = data.get("creador_nombre")
        # Este campo no existe directamente en la tabla tareas.
        # Aparece cuando hacemos JOIN con usuarios y armamos un alias en SQL.

    @classmethod
    def guardar(cls, data):
        query = """
            INSERT INTO tareas (titulo, descripcion, fecha_entrega, estado, usuario_id)
            VALUES (%(titulo)s, %(descripcion)s, %(fecha_entrega)s, %(estado)s, %(usuario_id)s);
        """
        return connectToMySQL(cls.db).query_db(query, data)

    @classmethod
    def obtener_todas_con_creador(cls):
        query = """
            SELECT tareas.*,
                   CONCAT(usuarios.nombre, ' ', usuarios.apellido) AS creador_nombre
            FROM tareas
            JOIN usuarios ON tareas.usuario_id = usuarios.id
            ORDER BY tareas.fecha_entrega ASC, tareas.id DESC;
        """
        resultados = connectToMySQL(cls.db).query_db(query)
        tareas = []

        for fila in resultados or []:
            tareas.append(cls(fila))

        return tareas

    @classmethod
    def obtener_una_con_creador(cls, data):
        query = """
            SELECT tareas.*,
                   CONCAT(usuarios.nombre, ' ', usuarios.apellido) AS creador_nombre
            FROM tareas
            JOIN usuarios ON tareas.usuario_id = usuarios.id
            WHERE tareas.id = %(id)s;
        """
        resultado = connectToMySQL(cls.db).query_db(query, data)

        if not resultado:
            return False

        return cls(resultado[0])

    @classmethod
    def actualizar(cls, data):
        query = """
            UPDATE tareas
            SET titulo = %(titulo)s,
                descripcion = %(descripcion)s,
                fecha_entrega = %(fecha_entrega)s,
                estado = %(estado)s
            WHERE id = %(id)s;
        """
        return connectToMySQL(cls.db).query_db(query, data)

    @classmethod
    def borrar(cls, data):
        query = "DELETE FROM tareas WHERE id = %(id)s;"
        return connectToMySQL(cls.db).query_db(query, data)

    @staticmethod
    def validar_tarea(formulario):
        es_valido = True
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        # Dejamos la fecha de hoy lista para compararla con la fecha del formulario.

        if len(formulario["titulo"].strip()) < 3:
            flash("El título debe tener al menos 3 caracteres.", "tarea")
            es_valido = False

        if len(formulario["descripcion"].strip()) < 10:
            flash("La descripción debe explicar mejor la tarea.", "tarea")
            es_valido = False

        if formulario["fecha_entrega"] == "":
            flash("La fecha de entrega es obligatoria.", "tarea")
            es_valido = False
        elif formulario["fecha_entrega"] < fecha_hoy:
            flash("La fecha de entrega no puede quedar en el pasado.", "tarea")
            es_valido = False

        estados_validos = ["Pendiente", "En progreso", "Terminada"]
        if formulario["estado"] not in estados_validos:
            flash("El estado enviado no es válido.", "tarea")
            es_valido = False

        return es_valido
