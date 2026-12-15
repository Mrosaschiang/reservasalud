"""Regresión de seguridad del historial de citas."""

from urllib.parse import quote

from tests.caracterizacion.conftest import solicitud


def test_historial_no_interpreta_telefono_como_sql(cliente):
    r = cliente.post("/citas", json=solicitud(telefono="600111222"))
    assert r.status_code == 201

    entrada = quote("x' OR '1'='1", safe="")
    r = cliente.get(f"/pacientes/{entrada}/citas")

    assert r.status_code == 200
    assert r.json() == []
