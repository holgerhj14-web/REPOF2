"""
Modulo encargado de gestionar la clase Cliente de Software FJ.
Incluye validaciones, encapsulacion y herencia.
"""

from entidad import Entidad
from excepciones import ErrorValidacion


class Cliente(Entidad):
    """Representa un cliente registrado en el sistema."""

    def __init__(self, identificador, nombre, correo, telefono):
        # Inicializamos la clase padre Entidad.
        super().__init__(identificador)

        # Validamos los datos antes de almacenarlos.
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        """Consulta el nombre del cliente."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        """Valida y asigna el nombre del cliente."""
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion("El nombre no puede estar vacío.")

        self.__nombre = valor.strip()

    @property
    def correo(self):
        """Consulta el correo del cliente."""
        return self.__correo

    @correo.setter
    def correo(self, valor):
        """Valida y asigna el correo del cliente."""
        if not isinstance(valor, str) or "@" not in valor or "." not in valor:
            raise ErrorValidacion("El correo electrónico no es válido.")

        self.__correo = valor.strip()

    @property
    def telefono(self):
        """Consulta el teléfono del cliente."""
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        """Valida y asigna el teléfono del cliente."""
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion("El teléfono no puede estar vacío.")

        self.__telefono = valor.strip()

    def describir(self):
        """Devuelve una descripción general del cliente."""
        return (
            f"Cliente: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"Teléfono: {self.telefono}"
        )

    def __str__(self):
        """Representación legible del cliente."""
        return self.describir()