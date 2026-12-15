# ADR-0002: Verificar la arquitectura mediante contratos automáticos

- **Estado:** propuesta
- **Fecha:** 2026-12-15
- **Decisores:** equipo de desarrollo y revisor técnico.

## Contexto

- Problema: mantener la independencia entre las capas de ReservaSalud.
- Riesgo: introducir dependencias tecnológicas en el dominio.
- E11a: dos contratos incumplidos durante la prueba negativa.
- E11b: tres contratos cumplidos tras restaurar el código.


## Opciones consideradas

1. Revisión manual: sencilla, pero dependiente del criterio humano.
2. Pruebas mediante AST: personalizables, pero requieren mantenimiento adicional.
3. Import-linter: comprobación automática de contratos de dependencia.
4. No incorporar controles: menor coste inicial, mayor riesgo arquitectónico.

## Decisión

- Herramienta seleccionada: import-linter.
- Control de dependencias directas y transitivas.
- Integración en pre-commit y en el pipeline CI.
- Justificación de las excepciones mediante ADR.


## Consecuencias

### Positivas

- Detección temprana de incumplimientos arquitectónicos.
- Menor acoplamiento entre capas.
- Mayor mantenibilidad y testabilidad.
- Comprobaciones automáticas y repetibles.

### Negativas

- Mantenimiento de una herramienta adicional.
- Necesidad de actualizar los contratos al evolucionar la arquitectura.
- Posibilidad de bloquear cambios legítimos si existen contratos incorrectos.

### Indicadores y umbrales

| Indicador | Umbral |
|---|---|
| Contratos cumplidos | 3 de 3 |
| Contratos incumplidos | 0 |
| Evidencias de validación | E11a y E11b |


