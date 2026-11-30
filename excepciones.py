"""
Modulo encargado de definir las excepciones personalizadas
del sistema Software FJ.
"""


class ErrorSistema(Exception):
    """Excepcion base para errores propios del sistema."""
    pass


class ErrorValidacion(ErrorSistema):
    """Error cuando un dato no cumple las validaciones."""
    pass


class ErrorReserva(ErrorSistema):
    """Error relacionado con las reservas."""
    pass


class ErrorServicio(ErrorSistema):
    """Error relacionado con los servicios."""
    pass


class ErrorOperacion(ErrorSistema):
    """Error cuando una operacion no puede ejecutarse."""
    pass