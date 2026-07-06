import pymysql.cursors
# Importamos PyMySQL para hablar con la base de datos MySQL desde Python.


class MySQLConnection:
    # Esta clase se encarga de abrir una conexión y ejecutar consultas.
    # La gracia de tener esta clase separada es no repetir la conexión
    # en cada modelo una y otra vez.

    def __init__(self, db):
        # db será el nombre de la base de datos que queremos usar.
        # Ojo con user y password: cada alumno debe poner los suyos.
        self.connection = pymysql.connect(
            host="localhost",
            user="root",
            password="root",
            db=db,
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )
        # DictCursor hace que cada fila vuelva como diccionario.
        # Eso es mucho más cómodo que trabajar con índices como [0], [1], [2].

    def query_db(self, query, data=None):
        # Este método recibe dos cosas:
        # 1. el query SQL
        # 2. los datos que van a rellenar ese query
        # Ejemplo: %(email)s se completa con el valor que venga en data["email"].
        with self.connection.cursor() as cursor:
            try:
                query = cursor.mogrify(query, data)
                # mogrify arma la consulta completa.
                # Sirve harto para depurar porque muestra el SQL final.

                print("Running Query:", query)
                cursor.execute(query, data)
                # Aquí sí se ejecuta la consulta.

                if query.lower().find("insert") >= 0:
                    # Si hicimos un INSERT, normalmente nos interesa saber
                    # qué id se creó recién.
                    self.connection.commit()
                    return cursor.lastrowid

                if query.lower().find("select") >= 0:
                    # Si hicimos un SELECT, devolvemos todas las filas encontradas.
                    return cursor.fetchall()

                # Si llegó acá, seguramente fue un UPDATE o un DELETE.
                self.connection.commit()
                return True
            except Exception as error:
                print("Algo salió mal en la consulta:", error)
                return False
            finally:
                self.connection.close()
                # Cerramos la conexión sí o sí.
                # Esto evita dejar conexiones abiertas por accidente.


def connectToMySQL(db):
    # Esta función existe para no escribir MySQLConnection(...)
    # cada vez que queramos conectarnos.
    return MySQLConnection(db)
