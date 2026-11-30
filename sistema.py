"""
Modulo principal de gestion del sistema Software FJ.
Administra clientes, servicios y reservas mediante listas.
"""

import logging

from excepciones import (
    ErrorSistema,
    ErrorValidacion,
    ErrorReserva,
    ErrorServicio
)


class SistemaGestion:
    """Administra las operaciones generales de Software FJ."""

    def __init__(self):
        """Inicializa las listas y configura el registro de eventos."""

        self.clientes = []
        self.servicios = []
        self.reservas = []

        logging.basicConfig(
            filename="logs.txt",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            encoding="utf-8",
            force=True
        )

        logging.info("Sistema Software FJ iniciado.")

    def registrar_cliente(self, cliente):
        """Registra un cliente después de validar su información."""

        try:
            if cliente is None:
                raise ErrorValidacion("El cliente no puede estar vacío.")

            if any(c.identificador == cliente.identificador
                   for c in self.clientes):
                raise ErrorValidacion("El cliente ya está registrado.")

            self.clientes.append(cliente)

        except ErrorSistema:
            logging.exception("Error al registrar cliente.")
            raise

        else:
            logging.info(
                "Cliente %s registrado correctamente.",
                cliente.identificador
            )
            return True

    def registrar_servicio(self, servicio):
        """Registra un servicio disponible en el sistema."""

        try:
            if servicio is None:
                raise ErrorValidacion("El servicio no puede estar vacío.")

            if any(s.identificador == servicio.identificador
                   for s in self.servicios):
                raise ErrorValidacion("El servicio ya está registrado.")

            servicio.validar()
            self.servicios.append(servicio)

        except ErrorSistema:
            logging.exception("Error al registrar servicio.")
            raise

        else:
            logging.info(
                "Servicio %s registrado correctamente.",
                servicio.identificador
            )
            return True

    def buscar_cliente(self, identificador):
        """Busca un cliente por su identificador."""

        for cliente in self.clientes:
            if cliente.identificador == identificador:
                return cliente

        raise ErrorValidacion("No se encontró el cliente solicitado.")

    def buscar_servicio(self, identificador):
        """Busca un servicio por su identificador."""

        for servicio in self.servicios:
            if servicio.identificador == identificador:
                return servicio

        raise ErrorServicio("No se encontró el servicio solicitado.")

    def crear_reserva(self, identificador, cliente_id, servicio_id, duracion):
        """Crea una reserva utilizando clientes y servicios registrados."""

        try:
            cliente = self.buscar_cliente(cliente_id)
            servicio = self.buscar_servicio(servicio_id)

            from reserva import Reserva

            reserva = Reserva(
                identificador,
                cliente,
                servicio,
                duracion
            )

            if any(r.identificador == identificador
                   for r in self.reservas):
                raise ErrorValidacion("La reserva ya existe.")

            self.reservas.append(reserva)

        except ErrorSistema:
            logging.exception("Error al crear reserva.")
            raise

        except Exception as error:
            logging.exception("Error inesperado al crear reserva.")
            raise ErrorReserva(
                "No fue posible crear la reserva."
            ) from error

        else:
            logging.info("Reserva %s creada.", identificador)
            return reserva

        finally:
            logging.info("Finalizó el intento de creación de reserva.")

    def confirmar_reserva(self, identificador):
        """Busca y confirma una reserva."""

        try:
            reserva = self.buscar_reserva(identificador)
            return reserva.confirmar()

        except ErrorSistema:
            logging.exception("Error al confirmar reserva.")
            raise

    def cancelar_reserva(self, identificador):
        """Busca y cancela una reserva."""

        reserva = self.buscar_reserva(identificador)
        reserva.cancelar()
        return True

    def buscar_reserva(self, identificador):
        """Busca una reserva por su identificador."""

        for reserva in self.reservas:
            if reserva.identificador == identificador:
                return reserva

        raise ErrorReserva("No se encontró la reserva solicitada.")

    def listar_clientes(self):
        """Muestra los clientes registrados."""

        return [cliente.describir() for cliente in self.clientes]

    def listar_servicios(self):
        """Muestra los servicios registrados."""

        return [
            servicio.describir_servicio()
            for servicio in self.servicios
        ]

    def listar_reservas(self):
        """Muestra las reservas registradas."""

        return [reserva.describir() for reserva in self.reservas]

    def cerrar_sistema(self):
        """Registra el cierre del sistema."""

        logging.info("Sistema Software FJ finalizado.")