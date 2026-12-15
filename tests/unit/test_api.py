"""Pruebas HTTP con dependencias falsas."""

from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


def cliente():
    app = crear_app(
        Dependencias(
            RepositorioEnMemoria(),
            NotificadorEspia(),
            RelojFijo(datetime(2026, 11, 23, 9)),
        )
    )
    return TestClient(app)


def test_traduccion_404():
    with cliente() as c:
        r = c.delete("/citas/999")
        assert r.status_code == 404


def test_traduccion_422():
    with cliente() as c:
        r = c.post(
            "/citas",
            json={
                "paciente": "Prueba",
                "telefono": "123",
                "especialidad": "dermatologia",
                "inicio": "2026-11-30T10:00:00",
            },
        )
        assert r.status_code == 422
