"""
ESTRUCTURA DE DATOS: COLA (Queue) -> comportamiento FIFO (First In, First Out).

¿DÓNDE SE APLICA LA COLA EN ESTE PROYECTO?
------------------------------------------
La COLA se usa en DOS lugares:

1. HISTORIAL DE MOVIMIENTOS:
   Cada movimiento que realiza el jugador se ENCOLA. Así el historial queda
   guardado en el MISMO ORDEN en que ocurrió (el primero que se hizo es el
   primero de la lista) -> orden natural FIFO.

2. SUGERENCIAS / MOVIMIENTOS PENDIENTES:
   Cuando el jugador pide una pista, el solucionador calcula la secuencia de
   movimientos para ganar y los ENCOLA. Luego se atienden en orden (FIFO):
   el frente de la cola es el "próximo movimiento recomendado".

Se implementa una clase propia 'Cola' con comportamiento FIFO.
"""


class Cola:
    """Cola FIFO (historial y sugerencias del juego)."""

    def __init__(self):
        # _items[0] es el FRENTE (primero en salir).
        # _items[-1] es el FINAL (último en entrar).
        self._items = []

    # ------------------------------------------------------------------ #
    # Operaciones fundamentales de una cola
    # ------------------------------------------------------------------ #
    def encolar(self, elemento):
        """Agrega un elemento al FINAL de la cola (enqueue)."""
        self._items.append(elemento)

    def desencolar(self):
        """Quita y devuelve el elemento del FRENTE (dequeue). None si vacía."""
        if self.esta_vacia():
            return None
        return self._items.pop(0)

    def frente(self):
        """Devuelve (SIN quitar) el elemento del frente. None si vacía."""
        if self.esta_vacia():
            return None
        return self._items[0]

    # ------------------------------------------------------------------ #
    # Consultas de estado
    # ------------------------------------------------------------------ #
    def esta_vacia(self):
        return len(self._items) == 0

    def tamano(self):
        return len(self._items)

    # ------------------------------------------------------------------ #
    # Serialización / utilidades
    # ------------------------------------------------------------------ #
    def a_lista(self):
        """Devuelve una COPIA de los elementos (frente -> final)."""
        return list(self._items)

    def cargar(self, elementos):
        """Reemplaza el contenido con una lista dada (frente -> final)."""
        self._items = list(elementos)

    def limpiar(self):
        """Vacía por completo la cola."""
        self._items = []

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Cola(frente->final={self._items})"
