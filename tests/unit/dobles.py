"""Dobles de prueba: fake, spy y stub."""

from dataclasses import replace
from datetime import datetime

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    Profesional(1, "Dra. Lucía Ferrer", "cardiologia"),
    Profesional(2, "Dr. Andrés Molina", "cardiologia"),
    Profesional(4, "Dr. Pablo Santos", "dermatologia"),
    Profesional(5, "Dra. Elena Vidal", "dermatologia"),
]


class RepositorioEnMemoria:
    def __init__(self):
        self._citas = {}

    def profesionales_de(self, especialidad):
        return [p for p in PROFESIONALES if p.especialidad == especialidad]

    def citas_activas_de(self, profesional_id):
        return [
            c
            for c in self._citas.values()
            if c.profesional.id == profesional_id and c.estado == "activa"
        ]

    def guardar(self, cita: Cita):
        guardada = replace(cita, id=len(self._citas) + 1)
        self._citas[guardada.id] = guardada
        return guardada

    def obtener(self, cita_id):
        return self._citas.get(cita_id)

    def actualizar(self, cita):
        self._citas[cita.id] = cita

    def historial(self, telefono):
        return sorted(
            (c for c in self._citas.values() if c.telefono == telefono),
            key=lambda c: c.inicio,
        )


class NotificadorEspia:
    def __init__(self):
        self.enviados = []

    def enviar(self, telefono, asunto, texto):
        self.enviados.append((telefono, asunto, texto))


class RelojFijo:
    def __init__(self, momento: datetime):
        self.momento = momento

    def ahora(self):
        return self.momento
