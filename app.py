from flask_app import app
# Este archivo es el "botón de encendido" del proyecto.
# No queremos meter aquí toda la lógica, porque después se transforma en una bolsa de gatos.
# La idea es simple: importar la app ya configurada y levantar el servidor.

if __name__ == "__main__":
    # Esta condición significa:
    # "ejecuta esto solo si estoy corriendo este archivo directamente".
    # O sea, cuando hagas: python app.py
    # Si este archivo solo fue importado desde otro lado, esto no corre.

    app.run(debug=True)
    # debug=True nos ayuda mientras aprendemos porque:
    # 1. reinicia el servidor cuando guardamos cambios
    # 2. muestra errores más claros
    # En un proyecto real publicado, esto normalmente se desactiva.
