"""Pruebas unitarias sin infraestructura externa."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import (
    CancelarCita,
    ConsultarHistorial,
    ReservarCita,
)
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9)
INICIO = "2026-11-30T10:00:00"


@pytest.fixture
def entorno():
    repo = RepositorioEnMemoria()
    espia = NotificadorEspia()
    reloj = RelojFijo(AHORA)
    return repo, espia, reloj


def test_reservar_y_notificar(entorno):
    repo, espia, reloj = entorno

    cita = ReservarCita(repo, espia, reloj)("Paciente Uno", "600 111 222", "dermatologia", INICIO)

    assert cita.id == 1
    assert cita.profesional.nombre == "Dr. Pablo Santos"
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segundo_profesional(entorno):
    reservar = ReservarCita(*entorno)

    a = reservar("A", "600111222", "dermatologia", INICIO)
    b = reservar("B", "600111333", "dermatologia", INICIO)

    assert a.profesional.id == 4
    assert b.profesional.id == 5


def test_sin_disponibilidad(entorno):
    reservar = ReservarCita(*entorno)
    _, espia, _ = entorno

    reservar("A", "600111222", "dermatologia", INICIO)
    reservar("B", "600111333", "dermatologia", INICIO)

    with pytest.raises(SinDisponibilidad):
        reservar("C", "600111444", "dermatologia", INICIO)

    assert len(espia.enviados) == 2


def test_datos_invalidos(entorno):
    reservar = ReservarCita(*entorno)

    with pytest.raises(DatosNoValidos):
        reservar("A", "123", "dermatologia", INICIO)


def test_cancelar_inexistente(entorno):
    cancelar = CancelarCita(*entorno)

    with pytest.raises(CitaNoEncontrada):
        cancelar(999)


def test_cancelar_pasada(entorno):
    repo, espia, reloj = entorno
    cita = ReservarCita(*entorno)("A", "600111222", "dermatologia", INICIO)

    reloj.momento = cita.inicio + timedelta(hours=1)

    with pytest.raises(OperacionNoPermitida, match="ya ha pasado"):
        CancelarCita(repo, espia, reloj)(cita.id)


@pytest.mark.parametrize(
    "minutos,permitida",
    [(1441, True), (1440, True), (1439, False)],
)
def test_limite_cancelacion(entorno, minutos, permitida):
    repo, espia, reloj = entorno

    cita = ReservarCita(*entorno)("A", "600111222", "dermatologia", INICIO)

    reloj.momento = cita.inicio - timedelta(minutes=minutos)
    cancelar = CancelarCita(repo, espia, reloj)

    if permitida:
        cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "cancelada"
        assert espia.enviados[-1][1] == "Cita cancelada"
    else:
        with pytest.raises(OperacionNoPermitida):
            cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "activa"


def test_historial_normalizado(entorno):
    repo, _, _ = entorno
    cita = ReservarCita(*entorno)("A", "600111222", "dermatologia", INICIO)

    assert ConsultarHistorial(repo)("600 111 222") == [cita]
    assert ConsultarHistorial(repo)("600999999") == []
