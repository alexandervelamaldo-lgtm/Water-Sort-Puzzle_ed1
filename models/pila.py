"""
ESTRUCTURA DE DATOS: PILA (Stack) -> comportamiento LIFO (Last In, First Out).

¿DÓNDE SE APLICA LA PILA EN ESTE PROYECTO?
------------------------------------------
Cada RECIPIENTE / TUBO del juego "Water Sort Puzzle" se modela como una PILA:

    - El líquido SÓLO puede agregarse o quitarse por la PARTE SUPERIOR (la cima).
    - El último color que entra es el primero que sale.
    - Eso es EXACTAMENTE el comportamiento de una pila (LIFO).

Se implementa una clase propia 'Pila'. Internamente usamos una lista de Python
únicamente como almacenamiento, pero TODA la lógica del juego trabaja a través
de los métodos de esta clase (apilar, desapilar, cima, ...), nunca manipulando
la lista directamente desde fuera.
"""


class Pila:
    """Pila con capacidad máxima fija (los recipientes del juego)."""

    def __init__(self, capacidad=4):
        # _items: almacenamiento interno.
        # La BASE del recipiente es _items[0] y la CIMA es _items[-1].
        self._items = []
        self._capacidad = capacidad

    # ------------------------------------------------------------------ #
    # Operaciones fundamentales de una pila
    # ------------------------------------------------------------------ #
    def apilar(self, elemento):
        """Inserta un elemento en la CIMA (push). Devuelve True si lo logró."""
        if self.esta_llena():
            return False
        self._items.append(elemento)
        return True

    def desapilar(self):
        """Quita y devuelve el elemento de la CIMA (pop). None si está vacía."""
        if self.esta_vacia():
            return None
        return self._items.pop()

    def cima(self):
        """Devuelve (SIN quitar) el elemento de la cima (peek). None si vacía."""
        if self.esta_vacia():
            return None
        return self._items[-1]

    # ------------------------------------------------------------------ #
    # Consultas de estado
    # ------------------------------------------------------------------ #
    def esta_vacia(self):
        return len(self._items) == 0

    def esta_llena(self):
        return len(self._items) >= self._capacidad

    def tamano(self):
        return len(self._items)

    @property
    def capacidad(self):
        return self._capacidad

    # ------------------------------------------------------------------ #
    # Utilidades específicas del juego
    # ------------------------------------------------------------------ #
    def contar_cima(self):
        """
        Cuenta cuántos elementos IGUALES y CONSECUTIVOS hay desde la cima.

        Sirve para mover de golpe un "bloque" del mismo color y para que el
        solucionador calcule cuántas unidades se vierten en un movimiento.
        """
        if self.esta_vacia():
            return 0
        color = self._items[-1]
        cuenta = 0
        for elemento in reversed(self._items):
            if elemento == color:
                cuenta += 1
            else:
                break
        return cuenta

    def es_uniforme(self):
        """True si la pila está vacía o todos sus elementos son del mismo color."""
        if self.esta_vacia():
            return True
        return all(e == self._items[0] for e in self._items)

    def esta_completa(self):
        """True si el recipiente está lleno y de un solo color (recipiente resuelto)."""
        return self.esta_llena() and self.es_uniforme()

    # ------------------------------------------------------------------ #
    # Serialización (para enviar el estado al navegador / guardarlo)
    # ------------------------------------------------------------------ #
    def a_lista(self):
        """Devuelve una COPIA del contenido (de la base hacia la cima)."""
        return list(self._items)

    def cargar(self, elementos):
        """Reemplaza el contenido con una lista dada (base -> cima)."""
        self._items = list(elementos)

    # ------------------------------------------------------------------ #
    # Métodos "mágicos" de ayuda
    # ------------------------------------------------------------------ #
    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Pila(base->cima={self._items}, cap={self._capacidad})"
