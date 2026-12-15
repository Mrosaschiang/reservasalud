# ADR-0003: Eliminar la dependencia python-multipart

- **Estado:** propuesta
- **Fecha:** 2026-12-15
- **Decisores:** equipo de desarrollo y revisor técnico.

## Contexto

- Dependencia afectada: python-multipart 0.0.17.
- Trivy detectó cuatro vulnerabilidades de severidad alta.
- La funcionalidad de subir justificantes médicos fue aplazada.
- No se encontraron referencias al paquete en el código fuente.
- Ninguna dependencia instalada lo requiere.
- Evidencia: E13a.

## Opciones consideradas

1. Actualizar python-multipart a una versión corregida.
2. Eliminar la dependencia porque actualmente no se utiliza.
3. Mantener la dependencia y documentar la aceptación del riesgo.

## Decisión

- Eliminar python-multipart de requirements.in.
- Regenerar requirements.txt mediante pip-compile.
- Desinstalar el paquete del entorno virtual.
- Ejecutar las pruebas y verificar el análisis de Trivy.

### Justificación

- La dependencia no aporta funcionalidad al sistema actual.
- Actualizarla resolvería vulnerabilidades conocidas, pero mantendría una dependencia innecesaria.
- Eliminarla reduce la superficie de ataque y los costes de mantenimiento.
- Las pruebas permiten comprobar que su eliminación no afecta al comportamiento de la aplicación.

## Consecuencias

### Positivas

- Reducción de la superficie de ataque.
- Eliminación de una dependencia innecesaria.
- Menor riesgo de futuras vulnerabilidades asociadas al paquete.
- Simplificación del mantenimiento de dependencias.

### Negativas

- Será necesario incorporar una versión segura del paquete si se desarrolla la funcionalidad de carga de justificantes.

### Indicadores y umbrales

| Indicador | Objetivo |
|---|---|
| python-multipart en requirements.txt | Ausente |
| Vulnerabilidades altas corregibles en Trivy | 0 |
| Vulnerabilidades críticas corregibles en Trivy | 0 |
| Pruebas superadas | 50 de 50 |

## Evidencias

- E13a: detección inicial de vulnerabilidades.
- E13b: verificación posterior de los controles.
- PR #15.
