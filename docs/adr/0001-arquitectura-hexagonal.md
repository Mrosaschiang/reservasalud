# ADR-0001: Adoptar arquitectura hexagonal para citas-api

- **Estado:** propuesta
- **Fecha:** 2026-12-15
- **Decisores:** responsable de desarrollo, revisor asignado y Tech Lead.

## Contexto

La aplicación ReservaSalud presenta un acoplamiento elevado entre las reglas de negocio y los componentes tecnológicos.

El archivo src/citas_api/servicio_citas.py concentra la lógica de negocio, consultas SQL, notificaciones SMTP y excepciones HTTP.

El diagnóstico inicial muestra:

- Complejidad ciclomática máxima de 13.
- 10 cambios históricos en servicio_citas.py.
- Concentración del 80 % de los commits del archivo en una sola persona.
- Una vulnerabilidad de inyección SQL en el método historial().
- Necesidad de mejorar la capacidad de prueba y mantenimiento.

La deuda técnica inicial es de 36 minutos y el ratio de deuda es del 0,3 %.

Estos datos muestran que la calificación de mantenibilidad de SonarQube no refleja por sí sola todos los riesgos estructurales del servicio.

## Opciones consideradas

1. **Arquitectura hexagonal (puertos y adaptadores).**

   Separar el dominio de las tecnologías externas mediante interfaces y adaptadores.

2. **Capas clásicas sin inversión de dependencias.**

   Organizar el código por capas, manteniendo dependencias directas entre la lógica y la infraestructura.

3. **No refactorizar y probar únicamente de extremo a extremo.**

   Mantener la estructura actual y verificar el comportamiento mediante pruebas completas de la API.

## Decisión

Se propone adoptar arquitectura hexagonal utilizando el principio de inversión de dependencias.

El dominio contendrá las reglas de negocio y declarará los puertos necesarios.

La infraestructura implementará los adaptadores correspondientes:

- PostgreSQL mediante SQLAlchemy para persistencia.
- Mailpit y SMTP para notificaciones.
- Adaptadores de reloj para controlar el tiempo.
- FastAPI como adaptador de entrada HTTP.

Una raíz de composición será responsable de conectar los puertos con sus adaptadores.

Las pruebas podrán utilizar implementaciones falsas en memoria sin depender de servicios externos.

## Consecuencias

### Positivas

- Menor acoplamiento entre dominio e infraestructura.
- Mayor facilidad para realizar pruebas unitarias.
- Posibilidad de sustituir servicios externos.
- Mejor separación de responsabilidades.
- Mayor facilidad para mantener y evolucionar el sistema.

### Negativas

- Coste inicial de refactorización.
- Mayor número de módulos e interfaces.
- Necesidad de aprender y mantener una nueva estructura.
- Posibilidad de introducir errores durante la migración.

### Cómo sabremos si nos equivocamos

La decisión deberá revisarse si:

- Las pruebas del dominio siguen necesitando PostgreSQL o Mailpit.
- Se mantienen dependencias prohibidas entre dominio e infraestructura.
- La complejidad de las funciones refactorizadas no disminuye.
- La separación introduce abstracciones innecesarias sin mejorar la capacidad de prueba.

Los indicadores serán los resultados de pytest, import-linter y Ruff C901.

Las pruebas de caracterización deberán permanecer en verde durante la refactorización.
