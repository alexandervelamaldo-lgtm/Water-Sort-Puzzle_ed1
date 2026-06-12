"""
PUNTO DE ENTRADA de la aplicación Flask (Water Sort Puzzle).

Arquitectura MVC:
  - models/       -> Modelo: estructuras de datos (Pila, Cola) y lógica (Juego).
  - controllers/  -> Controlador: rutas Flask que manejan las acciones del usuario.
  - views/        -> Vista: plantillas HTML + CSS + JavaScript.

Para ejecutar:
    pip install -r requirements.txt
    python app.py
Luego abre http://127.0.0.1:5000 en el navegador.
"""

from flask import Flask

from controllers.juego_controller import juego_bp


def crear_app():
    """Crea y configura la aplicación Flask (patrón Application Factory)."""
    app = Flask(
        __name__,
        template_folder="views/templates",   # dónde están las plantillas HTML
        static_folder="views/static",        # dónde están CSS y JS
    )

    # Clave para firmar las cookies de sesión.
    # En producción debe ser secreta y venir de una variable de entorno.
    app.secret_key = "water-sort-puzzle-clave-secreta-academica"

    # Registramos las rutas del juego (Blueprint del controlador).
    app.register_blueprint(juego_bp)

    return app


app = crear_app()


if __name__ == "__main__":
    # debug=True recarga el servidor al guardar cambios y muestra errores.
    app.run(host="127.0.0.1", port=5000, debug=True)
