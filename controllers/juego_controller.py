"""
CONTROLADOR (capa C de MVC).

Define las rutas de Flask mediante un Blueprint. Su responsabilidad es:
  - recibir las peticiones HTTP del navegador,
  - pedirle a la lógica del juego (models/juego.py) que actúe,
  - devolver el nuevo estado en formato JSON.

SOBRE LAS SESIONES
------------------
Usamos la SESIÓN de Flask (cookie firmada) sólo para guardar un identificador
único del jugador ('sid'). La partida en sí (objeto Juego) se guarda en el
diccionario del servidor PARTIDAS[sid].

¿Por qué así? El estado del juego (tubos + historial) puede crecer y no siempre
cabe cómodamente en una cookie (límite ~4 KB). Mantener el objeto en el servidor
es simple y suficiente para un proyecto académico/local. En un entorno de
producción se usaría una base de datos o Flask-Session + Redis.
"""

import uuid

from flask import Blueprint, render_template, request, jsonify, session

from models.juego import Juego, DIFICULTADES

# Blueprint: agrupa todas las rutas del juego.
juego_bp = Blueprint("juego", __name__)

# Almacén de partidas en memoria del servidor, indexado por id de sesión.
PARTIDAS = {}


def _sid():
    """Devuelve el id de sesión del jugador, creándolo si no existe."""
    sid = session.get("sid")
    if not sid:
        sid = uuid.uuid4().hex
        session["sid"] = sid
    return sid


def _obtener_partida():
    """Recupera la partida del jugador; si no hay, crea una nueva (fácil)."""
    sid = _sid()
    partida = PARTIDAS.get(sid)
    if partida is None:
        partida = Juego(dificultad="facil")
        PARTIDAS[sid] = partida
    return partida


# ---------------------------------------------------------------------- #
#  VISTA PRINCIPAL
# ---------------------------------------------------------------------- #
@juego_bp.route("/")
def index():
    """Renderiza la página del juego."""
    return render_template("index.html", dificultades=list(DIFICULTADES.keys()))


# ---------------------------------------------------------------------- #
#  API JSON
# ---------------------------------------------------------------------- #
@juego_bp.route("/api/estado", methods=["GET"])
def estado():
    """Devuelve el estado actual de la partida."""
    partida = _obtener_partida()
    return jsonify(partida.estado_publico())


@juego_bp.route("/api/nuevo", methods=["POST"])
def nuevo():
    """Crea una nueva partida con la dificultad indicada."""
    datos = request.get_json(silent=True) or {}
    dificultad = datos.get("dificultad", "facil")
    if dificultad not in DIFICULTADES:
        dificultad = "facil"

    partida = Juego(dificultad=dificultad)
    PARTIDAS[_sid()] = partida
    return jsonify(partida.estado_publico())


@juego_bp.route("/api/mover", methods=["POST"])
def mover():
    """Intenta mover líquido de un tubo 'origen' a uno 'destino'."""
    datos = request.get_json(silent=True) or {}
    try:
        origen = int(datos.get("origen"))
        destino = int(datos.get("destino"))
    except (TypeError, ValueError):
        return jsonify({"ok": False, "error": "Parámetros inválidos."}), 400

    partida = _obtener_partida()

    if not partida.movimiento_valido(origen, destino):
        return jsonify({
            "ok": False,
            "error": "Movimiento no permitido por las reglas.",
            "estado": partida.estado_publico(),
        })

    partida.mover(origen, destino)
    return jsonify({"ok": True, "estado": partida.estado_publico()})


@juego_bp.route("/api/deshacer", methods=["POST"])
def deshacer():
    """Deshace el último movimiento."""
    partida = _obtener_partida()
    ok = partida.deshacer()
    return jsonify({"ok": ok, "estado": partida.estado_publico()})


@juego_bp.route("/api/reiniciar", methods=["POST"])
def reiniciar():
    """Reinicia la partida al tablero inicial (mismo nivel)."""
    partida = _obtener_partida()
    partida.reiniciar()
    return jsonify({"ok": True, "estado": partida.estado_publico()})


@juego_bp.route("/api/sugerencia", methods=["POST"])
def sugerencia():
    """Devuelve el próximo movimiento recomendado (sin ejecutarlo)."""
    partida = _obtener_partida()
    movimiento = partida.sugerencia()
    if movimiento is None:
        return jsonify({"ok": False, "error": "No se encontró una sugerencia."})
    return jsonify({
        "ok": True,
        "sugerencia": movimiento,
        "estado": partida.estado_publico(),
    })


@juego_bp.route("/api/historial", methods=["GET"])
def historial():
    """Devuelve la lista de movimientos realizados (cola de historial)."""
    partida = _obtener_partida()
    return jsonify({"historial": partida.historial.a_lista()})
