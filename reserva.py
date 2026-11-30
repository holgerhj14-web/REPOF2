"""
Modulo encargado de gestionar las reservas de Software FJ.
Permite crear, confirmar, cancelar y procesar reservas.
"""

import logging

from entidad import Entidad
from excepciones import ErrorReserva, ErrorValidacion


class Reserva(Entidad):
    """Representa una reserva realizada por un cliente."""

    ESTADOS = ("Pendiente", "Confirmada", "Cancelada", "Procesada")

    def __init__(self, identificador, cliente, servicio, duracion):
        """Inicializa una reserva con sus datos principales."""

        super().__init__(identificador)

        if cliente is None:
            raise ErrorValidacion("Debe seleccionar un cliente.")

        if servicio is None:
            raise ErrorValidacion("Debe seleccionar un servicio.")

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ErrorValidacion("La duración debe ser un número positivo.")

        if not servicio.disponible:
            raise ErrorReserva("El servicio no está disponible.")

        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__estado = "Pendiente"
        self.__costo = 0

        logging.info("Reserva %s creada correctamente.", identificador)

    @property
    def cliente(self):
        """Permite consultar el cliente de la reserva."""
        return self.__cliente

    @property
    def servicio(self):
        """Permite consultar el servicio reservado."""
        return self.__servicio

    @property
    def duracion(self):
        """Permite consultar la duración de la reserva."""
        return self.__duracion

    @property
    def estado(self):
        """Permite consultar el estado actual."""
        return self.__estado

    @property
    def costo(self):
        """Permite consultar el costo calculado."""
        return self.__costo

    def describir(self):
        """Devuelve una descripción de la reserva."""
        return (
            f"Reserva: {self.identificador} | "
            f"Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Estado: {self.estado}"
        )

    def confirmar(self):
        """Confirma una reserva pendiente."""

        try:
            if self.__estado != "Pendiente":
                raise ErrorReserva(
                    "Solo se pueden confirmar reservas pendientes."
                )

            self.__servicio.validar()
            self.__costo = self.__servicio.calcular_costo(
                self.__duracion
            )

        except ErrorReserva:
            logging.exception("Error al confirmar la reserva %s.", self.identificador)
            raise

        except Exception as error:
            logging.exception("Error inesperado al confirmar la reserva.")
            raise ErrorReserva(
                "No fue posible confirmar la reserva."
            ) from error

        else:
            self.__estado = "Confirmada"
            logging.info("Reserva %s confirmada.", self.identificador)
            return self.__costo

        finally:
            logging.info(
                "Finalizó el intento de confirmación de %s.",
                self.identificador
            )

    def cancelar(self):
        """Cancela una reserva que todavía puede cancelarse."""

        if self.__estado not in ("Pendiente", "Confirmada"):
            raise ErrorReserva(
                "La reserva no puede cancelarse en su estado actual."
            )

        self.__estado = "Cancelada"
        logging.info("Reserva %s cancelada.", self.identificador)

    def procesar(self):
        """Procesa una reserva previamente confirmada."""

        try:
            if self.__estado != "Confirmada":
                raise ErrorReserva(
                    "La reserva debe estar confirmada para procesarse."
                )

        except ErrorReserva:
            logging.exception("No se pudo procesar la reserva.")
            raise

        else:
            self.__estado = "Procesada"
            logging.info("Reserva %s procesada correctamente.", self.identificador)

        finally:
            logging.info(
                "Finalizó el intento de procesamiento de %s.",
                self.identificador
            )