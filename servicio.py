"""
Modulo de servicios de Software FJ.
Define la clase abstracta Servicio y sus tres especializaciones.
"""

from abc import ABC, abstractmethod
from excepciones import ErrorServicio, ErrorValidacion


class Servicio(ABC):
    """Clase abstracta que define la estructura de los servicios."""

    def __init__(self, identificador, nombre, tarifa):
        if not identificador or not nombre:
            raise ErrorValidacion(
                "El identificador y el nombre son obligatorios."
            )

        if not isinstance(tarifa, (int, float)) or tarifa <= 0:
            raise ErrorServicio("La tarifa debe ser un valor positivo.")

        self.identificador = identificador
        self.nombre = nombre
        self.tarifa = tarifa
        self.__disponible = True

    @property
    def disponible(self):
        """Consulta el estado de disponibilidad del servicio."""
        return self.__disponible

    def cambiar_disponibilidad(self, estado):
        """Modifica la disponibilidad del servicio."""
        if not isinstance(estado, bool):
            raise ErrorValidacion(
                "La disponibilidad debe ser True o False."
            )

        self.__disponible = estado

    @abstractmethod
    def calcular_costo(self, duracion):
        """Calcula el costo según las reglas del servicio."""
        pass

    @abstractmethod
    def describir_servicio(self):
        """Describe las características del servicio."""
        pass

    @abstractmethod
    def validar(self):
        """Valida las condiciones particulares del servicio."""
        pass


class ServicioSala(Servicio):
    """Servicio de alquiler de salas."""

    def __init__(self, identificador, nombre, tarifa, capacidad):
        super().__init__(identificador, nombre, tarifa)

        if not isinstance(capacidad, int) or capacidad <= 0:
            raise ErrorValidacion(
                "La capacidad de la sala debe ser positiva."
            )

        self.capacidad = capacidad

    def calcular_costo(self, duracion):
        """Calcula el costo por horas de uso de la sala."""
        self.validar()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("La duración debe ser positiva.")

        return self.tarifa * duracion

    def describir_servicio(self):
        """Describe el servicio de sala."""
        return (
            f"Sala: {self.nombre} | "
            f"Capacidad: {self.capacidad} personas | "
            f"Tarifa por hora: ${self.tarifa:,.0f}"
        )

    def validar(self):
        """Valida las condiciones de la sala."""
        if not self.disponible:
            raise ErrorServicio("La sala no está disponible.")

        return True


class ServicioEquipo(Servicio):
    """Servicio de alquiler de equipos tecnológicos."""

    def __init__(self, identificador, nombre, tarifa, tipo_equipo):
        super().__init__(identificador, nombre, tarifa)

        if not isinstance(tipo_equipo, str) or not tipo_equipo.strip():
            raise ErrorValidacion("El tipo de equipo es obligatorio.")

        self.tipo_equipo = tipo_equipo.strip()

    def calcular_costo(self, duracion):
        """Calcula el costo por días de alquiler."""
        self.validar()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("La duración debe ser positiva.")

        return self.tarifa * duracion

    def describir_servicio(self):
        """Describe el equipo disponible para alquiler."""
        return (
            f"Equipo: {self.nombre} | "
            f"Tipo: {self.tipo_equipo} | "
            f"Tarifa por día: ${self.tarifa:,.0f}"
        )

    def validar(self):
        """Valida las condiciones del equipo."""
        if not self.disponible:
            raise ErrorServicio("El equipo no está disponible.")

        return True


class ServicioAsesoria(Servicio):
    """Servicio de asesorías especializadas."""

    def __init__(self, identificador, nombre, tarifa, especialidad):
        super().__init__(identificador, nombre, tarifa)

        if not isinstance(especialidad, str) or not especialidad.strip():
            raise ErrorValidacion("La especialidad es obligatoria.")

        self.especialidad = especialidad.strip()

    def calcular_costo(self, duracion):
        """Calcula el costo de la asesoría por horas."""
        self.validar()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("La duración debe ser positiva.")

        return self.tarifa * duracion

    def describir_servicio(self):
        """Describe la asesoría especializada."""
        return (
            f"Asesoría: {self.nombre} | "
            f"Especialidad: {self.especialidad} | "
            f"Tarifa por hora: ${self.tarifa:,.0f}"
        )

    def validar(self):
        """Valida las condiciones de la asesoría."""
        if not self.disponible:
            raise ErrorServicio("La asesoría no está disponible.")

        return True