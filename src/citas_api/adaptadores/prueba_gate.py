"""Caso temporal para comprobar la regla de Semgrep."""

from sqlalchemy import text


def consulta_prueba():
    numero = str(1)
    return text(f"SELECT {numero}")
