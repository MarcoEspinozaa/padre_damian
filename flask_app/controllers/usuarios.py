from flask import flash, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

from flask_app import app
from flask_app.models.usuario import Usuario


@app.route("/")
def index():
    # Esta ruta es la puerta de entrada.
    # Si alguien ya inició sesión, no tiene mucho sentido mandarlo otra vez al login.
    if "usuario_id" in session:
        return redirect("/dashboard")

    return redirect("/entrar")


@app.route("/entrar")
def vista_entrar():
    # Mostramos una sola página con login y registro.
    return render_template("entrar.html")


@app.route("/registro", methods=["POST"])
def procesar_registro():
    # methods=["POST"] significa que esta ruta acepta datos enviados desde formularios.
    if not Usuario.validar_registro(request.form):
        return redirect("/entrar")

    password_encriptada = generate_password_hash(request.form["contrasena"])
    # Nunca guardamos contraseñas tal cual las escribió el usuario.
    # Se encriptan para proteger la cuenta incluso si alguien accediera a la base de datos.

    data = {
        "nombre": request.form["nombre"],
        "apellido": request.form["apellido"],
        "email": request.form["email"],
        "contrasena": password_encriptada
    }

    usuario_id = Usuario.guardar(data)
    # Como guardar() hace un INSERT, nos devuelve el id recién creado.

    session["usuario_id"] = usuario_id
    session["nombre"] = request.form["nombre"]
    # Guardamos datos en session para recordar quién está logueado.

    return redirect("/dashboard")


@app.route("/login", methods=["POST"])
def procesar_login():
    usuario = Usuario.obtener_por_email({"email": request.form["email"]})

    if not usuario:
        flash("Ese correo no está registrado.", "login")
        return redirect("/entrar")

    if not check_password_hash(usuario.contrasena, request.form["contrasena"]):
        flash("La contraseña no coincide.", "login")
        return redirect("/entrar")

    session["usuario_id"] = usuario.id
    session["nombre"] = usuario.nombre

    return redirect("/dashboard")


@app.route("/logout")
def logout():
    session.clear()
    # clear() borra todo lo que haya guardado en la sesión.
    # Es la forma más simple de cerrar sesión.
    return redirect("/entrar")
