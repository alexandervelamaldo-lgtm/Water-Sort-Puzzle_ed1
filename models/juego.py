"""
LÓGICA PRINCIPAL DEL JUEGO "Water Sort Puzzle".

Aquí se combinan las estructuras de datos:

  * PILA  (models/pila.py) -> cada TUBO/recipiente es una Pila.
  * COLA  (models/cola.py) -> el HISTORIAL de movimientos y la lista de
                              SUGERENCIAS pendientes son Colas.

Además se incluye un pequeño SOLUCIONADOR (búsqueda BFS) que sirve para:
  - garantizar que el nivel generado tenga solución, y
  - calcular pistas para el jugador.

Notas de diseño:
  - Internamente los colores se representan como NÚMEROS (0, 1, 2, ...) para
    que el solucionador sea rápido. Al enviar el estado a la vista se traducen
    a NOMBRES de color (ver COLORES).
"""

import random
from collections import deque

from models.pila import Pila
from models.cola import Cola


# Paleta de colores lógicos. El índice (0,1,2,...) se usa internamente;
# el nombre se usa en el front-end (cada nombre tiene su clase CSS).
COLORES = [
    "rojo", "azul", "naranja", "verde", "morado",
    "amarillo", "cian", "rosa", "marron", "lima",
]

# Configuración de cada nivel de dificultad:
#   colores -> cuántos colores distintos (= cuántos tubos "llenos")
#   vacios  -> cuántos tubos vacíos auxiliares se agregan
DIFICULTADES = {
    "facil":   {"colores": 3, "vacios": 2},
    "medio":   {"colores": 5, "vacios": 2},
    "dificil": {"colores": 7, "vacios": 2},
}


class Juego:
    """Representa una partida completa de Water Sort Puzzle."""

    def __init__(self, dificultad="facil", capacidad=4):
        self.capacidad = capacidad          # niveles por recipiente (ej. 4)
        self.dificultad = dificultad
        self.num_colores = 0

        self.tubos = []                     # lista de Pila (los recipientes)
        self.estado_inicial = []            # copia del tablero inicial (para reiniciar)

        self.historial = Cola()             # COLA: movimientos ya realizados
        self.sugerencias = Cola()           # COLA: movimientos sugeridos pendientes
        self.deshacer_pila = []             # PILA auxiliar (LIFO) para "deshacer"

        self.movimientos = 0

        self.nuevo_juego(dificultad)

    # ================================================================== #
    #  GENERACIÓN DEL NIVEL
    # ================================================================== #
    def nuevo_juego(self, dificultad=None):
        """Crea una nueva partida (tablero aleatorio y resoluble)."""
        if dificultad and dificultad in DIFICULTADES:
            self.dificultad = dificultad

        config = DIFICULTADES.get(self.dificultad, DIFICULTADES["facil"])
        self.num_colores = config["colores"]
        vacios = config["vacios"]

        self.tubos = self._generar_tubos(self.num_colores, vacios)
        # Guardamos una copia exacta del inicio para poder "reiniciar".
        self.estado_inicial = [pila.a_lista() for pila in self.tubos]

        # Reiniciamos contadores y colas.
        self.historial = Cola()
        self.sugerencias = Cola()
        self.deshacer_pila = []
        self.movimientos = 0

    def _generar_tubos(self, num_colores, vacios):
        """
        Construye los recipientes mezclando los colores al azar y se asegura
        (mediante el solucionador) de que el nivel tenga solución.
        """
        for _intento in range(60):
            # 1) Creamos 'capacidad' porciones de cada color.
            segmentos = []
            for color in range(num_colores):
                segmentos.extend([color] * self.capacidad)
            random.shuffle(segmentos)

            # 2) Repartimos las porciones en los tubos de colores.
            tubos = []
            indice = 0
            for _ in range(num_colores):
                pila = Pila(self.capacidad)
                for _ in range(self.capacidad):
                    pila.apilar(segmentos[indice])
                    indice += 1
                tubos.append(pila)

            # 3) Agregamos los tubos vacíos auxiliares.
            for _ in range(vacios):
                tubos.append(Pila(self.capacidad))

            estado = self._estado_de(tubos)

            # 4) Validamos: que no esté ya ganado y que sea resoluble.
            if self._estado_ganado(estado, self.capacidad):
                continue
            if self._resolver(estado, limite_nodos=60000) is not None:
                return tubos

        # Si tras muchos intentos no se verificó (muy raro), se devuelve igual.
        return tubos

    # ================================================================== #
    #  MOVIMIENTOS
    # ================================================================== #
    def movimiento_valido(self, origen, destino):
        """
        Reglas del juego. Un movimiento es válido si:
          - origen y destino son distintos y existen,
          - el recipiente ORIGEN no está vacío,
          - el recipiente DESTINO no está lleno,
          - el destino está vacío O su color superior coincide con el del origen.
        """
        if origen == destino:
            return False
        if not (0 <= origen < len(self.tubos)):
            return False
        if not (0 <= destino < len(self.tubos)):
            return False

        pila_origen = self.tubos[origen]
        pila_destino = self.tubos[destino]

        if pila_origen.esta_vacia():
            return False
        if pila_destino.esta_llena():
            return False
        if pila_destino.esta_vacia():
            return True
        return pila_origen.cima() == pila_destino.cima()

    def mover(self, origen, destino):
        """
        Ejecuta un movimiento válido. Mueve TODO el bloque del mismo color que
        haya en la cima del origen y que quepa en el destino.
        Devuelve True si se realizó el movimiento.
        """
        if not self.movimiento_valido(origen, destino):
            return False

        pila_origen = self.tubos[origen]
        pila_destino = self.tubos[destino]

        color = pila_origen.cima()
        disponibles = pila_origen.contar_cima()                 # bloque a mover
        espacio = pila_destino.capacidad - pila_destino.tamano()
        cantidad = min(disponibles, espacio)

        # --- Aquí se ve la PILA en acción: desapilar del origen, apilar en destino ---
        for _ in range(cantidad):
            pila_destino.apilar(pila_origen.desapilar())

        self.movimientos += 1

        # --- Aquí se ve la COLA en acción: encolar el movimiento al historial ---
        self.historial.encolar({
            "n": self.movimientos,
            "origen": origen,
            "destino": destino,
            "cantidad": cantidad,
            "color": COLORES[color],
        })

        # Guardamos el movimiento en la PILA de deshacer (LIFO).
        self.deshacer_pila.append((origen, destino, cantidad))

        # Si el jugador siguió (o no) la sugerencia, actualizamos la cola de pistas.
        if not self.sugerencias.esta_vacia():
            siguiente = self.sugerencias.frente()
            if siguiente["origen"] == origen and siguiente["destino"] == destino:
                self.sugerencias.desencolar()   # cumplió la pista -> avanza la cola
            else:
                self.sugerencias.limpiar()       # se desvió del plan -> se descarta

        return True

    def deshacer(self):
        """Deshace el último movimiento usando la PILA de deshacer (LIFO)."""
        if not self.deshacer_pila:
            return False

        origen, destino, cantidad = self.deshacer_pila.pop()
        pila_origen = self.tubos[origen]
        pila_destino = self.tubos[destino]

        # Movimiento inverso: regresar el bloque del destino al origen.
        for _ in range(cantidad):
            pila_origen.apilar(pila_destino.desapilar())

        self.movimientos = max(0, self.movimientos - 1)

        # Quitamos el último registro del historial (la cola se reconstruye sin él).
        self._quitar_ultimo_historial()

        # Cualquier sugerencia previa deja de ser válida.
        self.sugerencias.limpiar()
        return True

    def reiniciar(self):
        """Vuelve la partida al tablero inicial (mismo nivel, sin movimientos)."""
        self.tubos = []
        for contenido in self.estado_inicial:
            pila = Pila(self.capacidad)
            pila.cargar(contenido)
            self.tubos.append(pila)

        self.historial = Cola()
        self.sugerencias = Cola()
        self.deshacer_pila = []
        self.movimientos = 0

    def _quitar_ultimo_historial(self):
        """Elimina el último elemento de la COLA de historial."""
        elementos = self.historial.a_lista()
        if elementos:
            elementos.pop()
            self.historial.cargar(elementos)

    # ================================================================== #
    #  CONDICIÓN DE VICTORIA
    # ================================================================== #
    def ha_ganado(self):
        """
        Se gana cuando CADA recipiente está vacío, o está lleno y con un solo
        color (es decir, no queda ningún recipiente "mezclado").
        """
        return self._estado_ganado(self._estado_actual(), self.capacidad)

    # ================================================================== #
    #  SUGERENCIAS (PISTAS)
    # ================================================================== #
    def sugerencia(self):
        """
        Devuelve el próximo movimiento recomendado {origen, destino} sin
        ejecutarlo. Si la cola de sugerencias está vacía, resuelve el tablero
        actual y ENCOLA toda la secuencia de movimientos ganadora.
        """
        if self.sugerencias.esta_vacia():
            camino = self._resolver(self._estado_actual(), limite_nodos=150000)
            if not camino:
                return None
            for (i, j) in camino:
                self.sugerencias.encolar({"origen": i, "destino": j})

        return self.sugerencias.frente()    # frente de la COLA = próxima pista

    # ================================================================== #
    #  SOLUCIONADOR (BFS) -> busca la secuencia de movimientos para ganar
    # ================================================================== #
    def _resolver(self, estado, limite_nodos=150000):
        """
        Búsqueda en anchura (BFS). Devuelve la lista de movimientos
        [(origen, destino), ...] que lleva a la victoria, o None si no la
        encuentra dentro del límite de nodos explorados.
        """
        capacidad = self.capacidad
        if self._estado_ganado(estado, capacidad):
            return []

        # 'visitados' usa una forma CANÓNICA del estado (tubos ordenados) para
        # tratar como iguales los estados que sólo difieren en el orden de los
        # tubos. Eso reduce muchísimo el espacio de búsqueda.
        visitados = {self._canonico(estado)}
        cola = deque()
        cola.append((estado, []))
        nodos = 0

        while cola:
            actual, camino = cola.popleft()
            nodos += 1
            if nodos > limite_nodos:
                return None

            for (i, j) in self._movimientos_posibles(actual, capacidad):
                nuevo = self._aplicar(actual, i, j, capacidad)
                clave = self._canonico(nuevo)
                if clave in visitados:
                    continue

                nuevo_camino = camino + [(i, j)]
                if self._estado_ganado(nuevo, capacidad):
                    return nuevo_camino

                visitados.add(clave)
                cola.append((nuevo, nuevo_camino))

        return None

    # ---- Helpers del solucionador (trabajan con tuplas, no con objetos Pila) ---- #
    @staticmethod
    def _movimientos_posibles(estado, capacidad):
        """Lista de movimientos (i, j) válidos para un estado dado (con podas)."""
        movimientos = []
        n = len(estado)
        for i in range(n):
            torre = estado[i]
            if not torre:
                continue
            color = torre[-1]
            # Si el tubo ya está resuelto (lleno y de un solo color) no se mueve.
            if len(torre) == capacidad and all(c == color for c in torre):
                continue
            for j in range(n):
                if i == j:
                    continue
                destino = estado[j]
                if len(destino) >= capacidad:
                    continue
                if destino and destino[-1] != color:
                    continue
                # Poda: mover un tubo de un solo color hacia un tubo vacío no aporta.
                if not destino and all(c == color for c in torre):
                    continue
                movimientos.append((i, j))
        return movimientos

    @staticmethod
    def _aplicar(estado, origen, destino, capacidad):
        """Devuelve el NUEVO estado tras verter el bloque superior origen->destino."""
        tubos = [list(t) for t in estado]
        color = tubos[origen][-1]

        cuenta = 0
        for c in reversed(tubos[origen]):
            if c == color:
                cuenta += 1
            else:
                break

        espacio = capacidad - len(tubos[destino])
        cantidad = min(cuenta, espacio)
        for _ in range(cantidad):
            tubos[destino].append(tubos[origen].pop())

        return tuple(tuple(t) for t in tubos)

    @staticmethod
    def _canonico(estado):
        """Forma canónica: tubos ordenados (el orden de los tubos no importa)."""
        return tuple(sorted(estado))

    @staticmethod
    def _estado_ganado(estado, capacidad):
        """True si todos los tubos están vacíos o llenos de un solo color."""
        for torre in estado:
            if not torre:
                continue
            if len(torre) != capacidad:
                return False
            if any(c != torre[0] for c in torre):
                return False
        return True

    # ================================================================== #
    #  SERIALIZACIÓN
    # ================================================================== #
    def _estado_de(self, tubos):
        """Convierte una lista de Pila a una tupla de tuplas (para el solver)."""
        return tuple(tuple(p.a_lista()) for p in tubos)

    def _estado_actual(self):
        return self._estado_de(self.tubos)

    def estado_publico(self):
        """
        Estado del juego LISTO PARA LA VISTA (JSON). Los colores se traducen
        de índices numéricos a nombres ("rojo", "azul", ...).
        """
        return {
            "tubos": [[COLORES[c] for c in p.a_lista()] for p in self.tubos],
            "capacidad": self.capacidad,
            "num_tubos": len(self.tubos),
            "movimientos": self.movimientos,
            "dificultad": self.dificultad,
            "ganado": self.ha_ganado(),
            "puede_deshacer": len(self.deshacer_pila) > 0,
            "historial": self.historial.a_lista(),
        }
