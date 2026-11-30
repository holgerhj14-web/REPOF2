"""
Modulo que define la clase abstracta Entidad.
Esta clase establece la estructura general de las entidades
que forman parte del sistema Software FJ.
"""

from abc import ABC, abstractmethod


class Entidad(ABC):
    """Clase abstracta que representa una entidad general."""

    def __init__(self, identificador):
        """Inicializa una entidad con un identificador."""
        if not identificador:
            raise ValueError("El identificador no puede estar vacío.")

        self.__identificador = identificador

    @property
    def identificador(self):
        """Permite consultar el identificador de la entidad."""
        return self.__identificador

    @abstractmethod
    def describir(self):
        """Método abstracto que deben implementar las clases derivadas."""
        pass