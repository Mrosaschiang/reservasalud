# B.4 — Reglas de negocio identificadas

## Reservar
- Especialidades: cardiología, dermatología y medicina general.
- Paciente y teléfono obligatorios.
- Teléfono válido: mínimo 9 dígitos.
- Fecha en formato ISO.
- No permite fechas pasadas.
- No permite fines de semana.
- Intervalos de 15 minutos.
- Horario: 08:00 a 19:30.
- Cardiología: 45 minutos.
- Resto de especialidades: 30 minutos.
- Asignación del primer profesional disponible.
- Sin disponibilidad: HTTP 409.

## Cancelar
- Cita inexistente: HTTP 404.
- Cita ya cancelada: HTTP 409.
- Cita pasada: HTTP 409.
- Menos de 24 horas de antelación: HTTP 409.
- Al cancelar se envía notificación.

## Dependencias externas
- PostgreSQL mediante SQLAlchemy.
- SMTP mediante Mailpit.
- Reloj del sistema mediante datetime.now().

## Hallazgo adicional
El método historial() construye una consulta SQL mediante
concatenación de texto con el teléfono recibido.
Existe riesgo de inyección SQL.
