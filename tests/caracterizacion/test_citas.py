"""Caracterización del comportamiento heredado de ReservaSalud."""

import os
from datetime import datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    "especialidad,duracion,profesional",
    [
        ("cardiologia", 45, "Dra. Lucía Ferrer"),
        ("dermatologia", 30, "Dr. Pablo Santos"),
        ("medicina_general", 30, "Dr. Javier Ortega"),
    ],
)
def test_duracion(cliente, especialidad, duracion, profesional):
    inicio = dia_laborable()
    r = cliente.post(
        "/citas",
        json=solicitud(especialidad=especialidad, inicio=inicio.isoformat()),
    )
    assert r.status_code == 201
    assert r.json()["profesional"] == profesional
    assert r.json()["fin"] == (inicio + timedelta(minutes=duracion)).isoformat()


@pytest.mark.parametrize(
    "campo,valor,mensaje",
    [
        ("especialidad", "neurologia", "Especialidad desconocida"),
        ("especialidad", "", "Especialidad desconocida"),
        ("paciente", "", "Faltan datos del paciente"),
        ("telefono", "", "Faltan datos del paciente"),
        ("telefono", "123", "Teléfono no válido"),
        ("telefono", "abcdefghij", "Teléfono no válido"),
        ("telefono", "12345678", "Teléfono no válido"),
        ("telefono", "600abc123", "Teléfono no válido"),
        ("inicio", "", "Fecha no válida"),
        ("inicio", "incorrecta", "Fecha no válida"),
    ],
)
def test_validaciones(cliente, campo, valor, mensaje):
    r = cliente.post("/citas", json=solicitud(**{campo: valor}))
    assert r.status_code == 422
    assert r.json()["detail"] == mensaje


@pytest.mark.parametrize(
    "hora,minuto,segundo,mensaje",
    [
        (7, 45, 0, "Fuera del horario de consulta"),
        (19, 45, 0, "Fuera del horario de consulta"),
        (10, 7, 0, "Las citas empiezan cada 15 minutos"),
        (10, 0, 1, "Las citas empiezan cada 15 minutos"),
    ],
)
def test_horario_invalido(cliente, hora, minuto, segundo, mensaje):
    inicio = dia_laborable(hora=hora, minuto=minuto).replace(second=segundo)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 422
    assert r.json()["detail"] == mensaje


@pytest.mark.parametrize("hora,minuto", [(8, 0), (10, 15), (10, 30), (19, 30)])
def test_horario_valido(cliente, hora, minuto):
    inicio = dia_laborable(hora=hora, minuto=minuto)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 201


@pytest.mark.parametrize("dia", [5, 6])
def test_fin_de_semana(cliente, dia):
    inicio = dia_laborable()
    while inicio.weekday() != dia:
        inicio += timedelta(days=1)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 422
    assert r.json()["detail"] == "La consulta no abre en fin de semana"


def test_fecha_pasada(cliente):
    inicio = datetime.now() - timedelta(days=7)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 422
    assert r.json()["detail"] == "No se puede reservar en el pasado"


def test_asignacion_y_agotamiento(cliente, buzon_sms):
    datos = solicitud()
    a = cliente.post("/citas", json=datos)
    b = cliente.post("/citas", json=datos)
    c = cliente.post("/citas", json=datos)

    assert a.status_code == 201
    assert b.status_code == 201
    assert a.json()["profesional"] == "Dr. Pablo Santos"
    assert b.json()["profesional"] == "Dra. Elena Vidal"
    assert c.status_code == 409
    assert c.json()["detail"] == "No hay profesionales libres"
    assert len(buzon_sms.mensajes()) == 2


def test_solapamiento_comportamiento_heredado(cliente):
    # La versión heredada solo detecta coincidencias de inicio.
    inicio = dia_laborable()
    a = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    b = cliente.post(
        "/citas",
        json=solicitud(inicio=(inicio + timedelta(minutes=15)).isoformat()),
    )
    assert a.status_code == b.status_code == 201
    assert a.json()["profesional"] == b.json()["profesional"]


def test_historial_vacio(cliente):
    r = cliente.get("/pacientes/600999999/citas")
    assert r.status_code == 200
    assert r.json() == []


def test_historial_separado(cliente):
    a = cliente.post("/citas", json=solicitud(telefono="600111222"))
    b = cliente.post("/citas", json=solicitud(telefono="600111333"))
    assert a.status_code == b.status_code == 201

    r = cliente.get("/pacientes/600111222/citas")
    assert r.status_code == 200
    assert [c["id"] for c in r.json()] == [a.json()["id"]]


def test_historial_ordenado(cliente):
    inicio = dia_laborable()
    a = cliente.post(
        "/citas",
        json=solicitud(inicio=(inicio + timedelta(hours=2)).isoformat()),
    )
    b = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert a.status_code == b.status_code == 201

    r = cliente.get("/pacientes/+34600111222/citas")
    assert r.status_code == 200
    assert [c["id"] for c in r.json()] == [2, 1]


def test_normalizacion_telefono(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))
    assert r.status_code == 201
    h = cliente.get("/pacientes/+34600111222/citas")
    assert h.status_code == 200
    assert len(h.json()) == 1
    assert buzon_sms.mensajes()[0]["para"] == "34600111222@sms.reservasalud.test"


def test_cancelar_inexistente(cliente):
    r = cliente.delete("/citas/99999")
    assert r.status_code == 404
    assert r.json()["detail"] == "La cita no existe"


def test_cancelar_correctamente(cliente, buzon_sms):
    a = cliente.post("/citas", json=solicitud())
    assert a.status_code == 201
    r = cliente.delete(f"/citas/{a.json()['id']}")
    assert r.status_code == 204

    h = cliente.get("/pacientes/+34600111222/citas")
    assert h.json()[0]["estado"] == "cancelada"
    assert [m["asunto"] for m in buzon_sms.mensajes()] == [
        "Cita confirmada",
        "Cita cancelada",
    ]


def test_cancelar_dos_veces(cliente):
    a = cliente.post("/citas", json=solicitud())
    assert a.status_code == 201
    assert cliente.delete("/citas/1").status_code == 204
    r = cliente.delete("/citas/1")
    assert r.status_code == 409
    assert r.json()["detail"] == "La cita ya estaba cancelada"


@pytest.mark.parametrize(
    "horas,mensaje",
    [
        (-12, "La cita ya ha pasado"),
        (12, "Solo se puede cancelar con 24 horas de antelación"),
    ],
)
def test_cancelar_restricciones(cliente, horas, mensaje):
    a = cliente.post("/citas", json=solicitud())
    assert a.status_code == 201

    inicio = datetime.now() + timedelta(hours=horas)
    motor = create_engine(os.environ["DATABASE_URL"])
    try:
        with motor.begin() as conn:
            conn.execute(
                text("UPDATE citas SET inicio=:i, fin=:f WHERE id=:id"),
                {
                    "i": inicio,
                    "f": inicio + timedelta(minutes=30),
                    "id": a.json()["id"],
                },
            )
    finally:
        motor.dispose()

    r = cliente.delete("/citas/1")
    assert r.status_code == 409
    assert r.json()["detail"] == mensaje


def test_reutilizar_franja_cancelada(cliente):
    datos = solicitud()

    assert cliente.post("/citas", json=datos).status_code == 201
    assert cliente.delete("/citas/1").status_code == 204

    r = cliente.post("/citas", json=datos)
    assert r.status_code == 201
    assert r.json()["profesional"] == "Dr. Pablo Santos"
