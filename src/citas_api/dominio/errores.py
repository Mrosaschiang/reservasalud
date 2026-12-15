"""Errores propios del dominio."""


class ErrorDeDominio(Exception):
    """Error base del dominio."""


class DatosNoValidos(ErrorDeDominio):
    """Solicitud incorrecta."""


class SinDisponibilidad(ErrorDeDominio):
    """No hay profesionales disponibles."""


class CitaNoEncontrada(ErrorDeDominio):
    """La cita no existe."""


class OperacionNoPermitida(ErrorDeDominio):
    """La operación incumple una regla de negocio."""
