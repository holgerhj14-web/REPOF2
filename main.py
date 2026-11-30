"""
Archivo principal del sistema Software FJ.
Ejecuta diez operaciones de prueba para verificar
el funcionamiento de clientes, servicios y reservas.
"""

import logging

from sistema import SistemaGestion
from cliente import Cliente
from servicio import (
    ServicioSala,
    ServicioEquipo,
    ServicioAsesoria
)
from excepciones import ErrorSistema


def ejecutar_pruebas():
    """Ejecuta las operaciones de prueba del sistema."""

    sistema = SistemaGestion()

    print("\n======================================")
    print("       SISTEMA SOFTWARE FJ")
    print("   Gestion de Clientes y Reservas")
    print("======================================")

    # OPERACION 1: Registrar un cliente valido.
    print("\n1. Registro de cliente valido")

    try:
        cliente1 = Cliente(
            "C001",
            "Carlos Rodriguez",
            "carlos@gmail.com",
            "3101234567"
        )
        sistema.registrar_cliente(cliente1)
        print("Cliente registrado:", cliente1)

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 2: Intentar registrar un cliente invalido.
    print("\n2. Registro de cliente invalido")

    try:
        cliente_invalido = Cliente(
            "C002",
            "",
            "correo_invalido",
            " "
        )
        sistema.registrar_cliente(cliente_invalido)

    except ErrorSistema as error:
        print("Error controlado:", error)

    # OPERACION 3: Registrar un servicio de sala.
    print("\n3. Registro de servicio de sala")

    try:
        sala = ServicioSala(
            "S001",
            "Sala de reuniones",
            50000,
            15
        )
        sistema.registrar_servicio(sala)
        print(sala.describir_servicio())

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 4: Registrar un servicio de equipos.
    print("\n4. Registro de servicio de equipos")

    try:
        equipo = ServicioEquipo(
            "S002",
            "Computador portatil",
            80000,
            "Portatil"
        )
        sistema.registrar_servicio(equipo)
        print(equipo.describir_servicio())

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 5: Registrar una asesoria.
    print("\n5. Registro de asesoria especializada")

    try:
        asesoria = ServicioAsesoria(
            "S003",
            "Asesoria informatica",
            100000,
            "Ingenieria de sistemas"
        )
        sistema.registrar_servicio(asesoria)
        print(asesoria.describir_servicio())

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 6: Intentar crear un servicio invalido.
    print("\n6. Creacion de servicio con tarifa invalida")

    try:
        servicio_invalido = ServicioEquipo(
            "S004",
            "Equipo defectuoso",
            -5000,
            "Computador"
        )
        sistema.registrar_servicio(servicio_invalido)

    except ErrorSistema as error:
        print("Error controlado:", error)

    # OPERACION 7: Crear una reserva valida.
    print("\n7. Creacion de reserva")

    try:
        reserva1 = sistema.crear_reserva(
            "R001",
            "C001",
            "S001",
            3
        )
        print(reserva1.describir())

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 8: Confirmar y procesar la reserva.
    print("\n8. Confirmacion y procesamiento")

    try:
        costo = sistema.confirmar_reserva("R001")
        print(f"Costo de la reserva: ${costo:,.0f}")

        reserva1.procesar()
        print("Estado final:", reserva1.estado)

    except ErrorSistema as error:
        print("Error:", error)

    # OPERACION 9: Intentar crear una reserva incorrecta.
    print("\n9. Intento de reserva con cliente inexistente")

    try:
        sistema.crear_reserva(
            "R002",
            "C999",
            "S002",
            2
        )

    except ErrorSistema as error:
        print("Error controlado:", error)

    # OPERACION 10: Crear y cancelar una reserva.
    print("\n10. Cancelacion de reserva")

    try:
        reserva2 = sistema.crear_reserva(
            "R003",
            "C001",
            "S002",
            2
        )

        sistema.cancelar_reserva("R003")
        print("Estado de la reserva:", reserva2.estado)

    except ErrorSistema as error:
        print("Error:", error)

    # Mostrar el resumen general del sistema.
    print("\n======================================")
    print("          RESUMEN GENERAL")
    print("======================================")

    print("\nCLIENTES:")
    for cliente in sistema.listar_clientes():
        print(cliente)

    print("\nSERVICIOS:")
    for servicio in sistema.listar_servicios():
        print(servicio)

    print("\nRESERVAS:")
    for reserva in sistema.listar_reservas():
        print(reserva)

    print("\n======================================")
    print("Pruebas finalizadas.")
    print("Revise el archivo logs.txt")
    print("======================================")

    sistema.cerrar_sistema()


if __name__ == "__main__":
    ejecutar_pruebas()