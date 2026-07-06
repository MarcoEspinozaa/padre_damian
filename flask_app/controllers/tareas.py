from flask import flash, redirect, render_template, request, session

from flask_app import app
from flask_app.models.tarea import Tarea


@app.route("/dashboard")
def dashboard():
    if "usuario_id" not in session:
        return redirect("/entrar")
        # Esto protege la ruta.
        # Si no hay sesión, no dejamos pasar al usuario.

    tareas = Tarea.obtener_todas_con_creador()
    return render_template("dashboard.html", tareas=tareas)


@app.route("/tareas/nueva")
def vista_nueva_tarea():
    if "usuario_id" not in session:
        return redirect("/entrar")

    return render_template("nueva_tarea.html")


@app.route("/tareas/crear", methods=["POST"])
def crear_tarea():
    if "usuario_id" not in session:
        return redirect("/entrar")

    if not Tarea.validar_tarea(request.form):
        return redirect("/tareas/nueva")

    data = {
        "titulo": request.form["titulo"],
        "descripcion": request.form["descripcion"],
        "fecha_entrega": request.form["fecha_entrega"],
        "estado": request.form["estado"],
        "usuario_id": session["usuario_id"]
    }
    # Ojo con esto: usuario_id lo tomamos desde la sesión, no desde el formulario.
    # Eso evita que alguien intente crear tareas "a nombre de otro".

    Tarea.guardar(data)
    return redirect("/dashboard")


@app.route("/tareas/<int:id>")
def ver_tarea(id):
    if "usuario_id" not in session:
        return redirect("/entrar")

    tarea = Tarea.obtener_una_con_creador({"id": id})

    if not tarea:
        flash("La tarea que intentaste ver no existe.", "general")
        return redirect("/dashboard")

    return render_template("ver_tarea.html", tarea=tarea)


@app.route("/tareas/<int:id>/editar")
def vista_editar_tarea(id):
    if "usuario_id" not in session:
        return redirect("/entrar")

    tarea = Tarea.obtener_una_con_creador({"id": id})

    if not tarea:
        flash("La tarea que intentaste editar no existe.", "general")
        return redirect("/dashboard")

    if session["usuario_id"] != tarea.usuario_id:
        flash("Solo el creador puede editar esta tarea.", "general")
        return redirect("/dashboard")
        # Este chequeo es súper importante.
        # Mostrar el botón de editar en HTML no basta.
        # Siempre hay que proteger también la ruta en el backend.

    return render_template("editar_tarea.html", tarea=tarea)


@app.route("/tareas/actualizar", methods=["POST"])
def actualizar_tarea():
    if "usuario_id" not in session:
        return redirect("/entrar")

    if not Tarea.validar_tarea(request.form):
        return redirect(f"/tareas/{request.form['id']}/editar")

    tarea_original = Tarea.obtener_una_con_creador({"id": request.form["id"]})

    if not tarea_original:
        flash("La tarea que intentaste actualizar no existe.", "general")
        return redirect("/dashboard")

    if session["usuario_id"] != tarea_original.usuario_id:
        flash("No puedes actualizar una tarea que no es tuya.", "general")
        return redirect("/dashboard")

    data = {
        "id": request.form["id"],
        "titulo": request.form["titulo"],
        "descripcion": request.form["descripcion"],
        "fecha_entrega": request.form["fecha_entrega"],
        "estado": request.form["estado"]
    }

    Tarea.actualizar(data)
    return redirect("/dashboard")


@app.route("/tareas/<int:id>/borrar")
def borrar_tarea(id):
    if "usuario_id" not in session:
        return redirect("/entrar")

    tarea = Tarea.obtener_una_con_creador({"id": id})

    if not tarea:
        flash("La tarea que intentaste borrar no existe.", "general")
        return redirect("/dashboard")

    if session["usuario_id"] != tarea.usuario_id:
        flash("No puedes borrar una tarea que no es tuya.", "general")
        return redirect("/dashboard")

    Tarea.borrar({"id": id})
    return redirect("/dashboard")
