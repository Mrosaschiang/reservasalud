# Plan de Aseguramiento de la Calidad (ACS)
## ReservaSalud · citas-api · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla inicial |
| 0.1 | 2026-12-15 | Mateo Rosas Chiang | Diagnóstico, requisitos RC, roles, gates, seguridad y riesgos |

## 1. Propósito, alcance y contexto

ReservaSalud es una plataforma SaaS de gestión de citas médicas para clínicas privadas. Este plan se aplica a citas-api, desarrollada en Python con FastAPI, SQLAlchemy y PostgreSQL. Mailpit simula el servicio de notificaciones SMS.

Los principales usuarios son los pacientes, el personal administrativo de las clínicas y el equipo de mantenimiento.

Características prioritarias según ISO/IEC 25010:2023:
- Seguridad: confidencialidad e integridad de los datos de pacientes.
- Fiabilidad: comportamiento correcto de reservas y cancelaciones.
- Mantenibilidad: modularidad y reducción de complejidad.
- Capacidad de interacción: respuestas correctas de la API.
- Capacidad de prueba: posibilidad de verificar las reglas sin depender de servicios externos.

### Línea base inicial

- 431 líneas de código según SonarQube.
- Deuda técnica: 36 minutos.
- Ratio de deuda: 0,3 %.
- Duplicación: 0 %.
- Complejidad ciclomática máxima: 13.
- Hotspot principal: servicio_citas.py.
- Inyección SQL identificada en el método historial().
- Cobertura no disponible en el análisis automático inicial.

### Requisitos de calidad medibles

| ID | Característica | Requisito | Verificación |
|---|---|---|---|
| RC-1 | Seguridad | Ninguna consulta SQL construida concatenando entradas del usuario. Cero vulnerabilidades altas o críticas fuera del plazo de corrección. | Semgrep, pruebas y Trivy |
| RC-2 | Fiabilidad | Todas las reglas críticas de reserva y cancelación deben disponer de pruebas automatizadas y pasar correctamente. | pytest |
| RC-3 | Mantenibilidad | Reducir la complejidad máxima de las funciones refactorizadas a V(G) ≤ 10. | Ruff C901 |
| RC-4 | Modularidad | Cero dependencias prohibidas entre dominio e infraestructura. | import-linter |
| RC-5 | Capacidad de prueba | Los casos de uso del dominio deben poder probarse sin levantar PostgreSQL ni Mailpit. | pytest con dobles de prueba |
| RC-6 | Eficiencia del rendimiento | Definir un SLO de latencia p95 para reservar citas, medido en condiciones representativas. | Pruebas de rendimiento en Lab 5 |

RC-6 queda pendiente de medición y definición numérica en el Lab 5.

## 2. Marco normativo

### RGPD
El sistema trata datos relacionados con citas médicas, que pueden revelar información de salud y constituyen categorías especiales de datos.

Se aplicarán:
- Minimización de datos.
- Limitación de finalidad.
- Confidencialidad e integridad.
- Control de acceso.
- Protección de los registros.
- Uso exclusivo de datos ficticios en pruebas, capturas y prompts de IA.

Se tendrán especialmente en cuenta los artículos 9 y 32 del RGPD.

### NIS2
Se considera NIS2 como referencia para la gestión de riesgos de ciberseguridad y la seguridad de los sistemas. Su aplicabilidad jurídica concreta deberá contrastarse con el análisis de la Práctica 2 y el ámbito de actividad de la entidad.

### AI Act
El asistente de sugerencia de huecos se considera provisionalmente de riesgo mínimo según el planteamiento del material docente. Esta clasificación se revisará en el Lab 3 cuando se incorpore la funcionalidad de IA.

Se mantendrá supervisión humana y no se permitirá que el asistente tome decisiones médicas autónomas.

## 3. Organización y roles

| Rol | Responsable | Función |
|---|---|---|
| Autor | Mateo Rosas Chiang | Desarrollo, pruebas y documentación |
| Revisor | p13772635-lgtm | Revisión y aprobación de Pull Requests |
| Tech Lead | Dr. Richard Avilés López | Orientación técnica y supervisión |

### Matriz RACI

R = Responsable de ejecutar.
A = Responsable de aprobar.
C = Consultado.
I = Informado.

| Actividad | Autor | Revisor | Tech Lead |
|---|---|---|---|
| Desarrollo | R | C | I |
| Pruebas | R | A | I |
| Revisión de PR | R | A | C |
| Decisiones arquitectónicas | R | C | A |
| Cambios en el plan ACS | R | A | C |
| Release | R | A | I |

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)

Se completará en el Lab 5, cuando existan mediciones de producción y pruebas de rendimiento.

## 5. Estándares y Definition of Done

Todo cambio deberá cumplir:

- Utilizar Conventional Commits.
- Estar relacionado con un Issue.
- Realizarse mediante una rama de trabajo y Pull Request.
- Tener descripción y justificación técnica.
- Superar los controles G0, G1 y G2.
- Contar con aprobación del revisor mediante G3.
- Mantener las pruebas de caracterización en verde.
- No introducir secretos ni vulnerabilidades conocidas sin tratar.
- Actualizar la documentación afectada.
- Resolver los comentarios de revisión.
- Declarar correctamente el uso de IA en docs/lab2-ia.md.
- No incorporar código generado por IA sin revisión y validación humana.

No se permitirán modificaciones directas en main.

## 6. Estrategia de pruebas

Se utilizará una pirámide de pruebas:

1. Pruebas unitarias: comprobarán las reglas del dominio de manera aislada.
2. Pruebas de integración: comprobarán la interacción con PostgreSQL y Mailpit.
3. Pruebas de extremo a extremo: comprobarán los principales flujos HTTP de la API.

Durante el Lab 2 se desarrollarán pruebas de caracterización para fijar el comportamiento heredado.

Se utilizarán:
- Particiones de equivalencia.
- Análisis de valores límite.
- Pruebas de reserva y cancelación.
- Pruebas de notificaciones.
- Pruebas de validación de entradas.
- Pruebas de regresión para la inyección SQL.

En la refactorización se emplearán dobles de prueba: fake, spy y stub.

Todos los datos utilizados serán ficticios.

## 7. Quality Gates

Cada gate dispone de criterio, umbral, acción, responsable y evidencia.

| Gate | Criterio y umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|
| G0 | Ruff sin errores, cero secretos y cero dependencias arquitectónicas prohibidas. | Hard: bloquear commit | Autor | pre-commit, Gitleaks, import-linter |
| G1 | Build y pruebas correctas; cero hallazgos bloqueantes de Semgrep y CVE altas/críticas corregibles en Trivy. | Hard: bloquear PR | CI y autor | GitHub Actions, E13 y E14 |
| G2 | Quality Gate Sonar way en verde para código nuevo. | Hard: bloquear PR | CI y autor | SonarQube Cloud |
| G3 | Una aprobación del propietario del código y checks obligatorios superados. | Hard: bloquear merge | Revisor | CODEOWNERS y ruleset |
| G4 | Despliegue seguro, imágenes verificadas y proceso GitOps correcto. | Planificado para Lab 4 | Equipo | Informes de despliegue y seguridad |
| G5 | Validación de nuevas funcionalidades mediante pruebas unitarias, integración y regresión. | Planificado para Lab 3 | Equipo | Informes de pruebas |
| G6 | Cumplimiento de SLO, observabilidad y resiliencia. | Planificado para Lab 5 | Equipo | Métricas, alertas y pruebas de resiliencia |

Estado:
- G0 a G3: implantado durante el Lab 2.
- G4 a G6: planificados para los siguientes laboratorios.

Los umbrales detallados de G4, G5 y G6 se concretarán cuando se implementen sus respectivos controles.

## 8. Seguridad y cadena de suministro

Se aplicarán los siguientes controles:

- Ruff para análisis estático básico.
- Gitleaks para detección de secretos.
- Semgrep para análisis de seguridad y detección de SQL construido mediante cadenas.
- Trivy para análisis de dependencias.
- SonarQube Cloud para calidad y seguridad del código.
- Dependabot para seguimiento de dependencias.
- Consultas SQL parametrizadas.
- Revisión de código mediante Pull Requests.

### Plazos de corrección

| Severidad | Plazo máximo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |

Se ha identificado una inyección SQL en historial(), dentro de src/citas_api/servicio_citas.py.

La vulnerabilidad permite consultar citas de otros pacientes mediante una entrada manipulada. Se ha creado un borrador privado de Security Advisory con severidad alta.

La vulnerabilidad no deberá divulgarse públicamente antes de su corrección y gestión mediante el aviso de seguridad.

## 9. Despliegue y gestión de cambios

Se completará en el Lab 4.

Se planifica utilizar:
- Contenedores.
- Imágenes verificadas y firmadas.
- Gestión de dependencias.
- Despliegues mediante GitOps.
- Revisión y trazabilidad de cambios.

## 10. Observabilidad e incidentes

Se completará en el Lab 5.

Se definirán registros, métricas, alertas y procedimientos de respuesta a incidentes.

## 11. Fiabilidad y resiliencia

Se completará en el Lab 5.

Se estudiarán disponibilidad, recuperación ante fallos, tolerancia a errores y pruebas de resiliencia.

## 12. Métricas e informes

### Línea base del diagnóstico

| Métrica | Valor inicial | Objetivo v1.0.0 | Resultado v1.0.0 |
|---|---:|---|---|
| Líneas de código | 431 | Medir | 415 |
| Deuda técnica | 36 min | Medir | 0 min |
| Ratio de deuda | 0,3 % | ≤ 0,3 % | 0 % |
| Duplicación | 0 % | 0 % | 0 % |
| Complejidad máxima V(G) | 13 | ≤ 10 en funciones refactorizadas | 8 |
| Vulnerabilidades de seguridad | 7 | 0 abiertas | 0 detectadas por SonarQube |
| Reliability issues | 18 | Medir | Pendiente de medición |
| Maintainability issues | 0 | 0 | Pendiente de medición |
| Cobertura | No disponible inicialmente | Medir | Pendiente de medición |
| Dependency risks | 11 | 0 vulnerabilidades altas/críticas corregibles | 0 bloqueantes según Trivy |
| Pruebas automatizadas | 1 | Ampliar | 50 superadas |
| Contratos de arquitectura | 0 | Cumplimiento total | 3 de 3 |

### Diagnótico del historial

| Archivo | Cambios | Suma V(G) | Hotspot |
|---|---:|---:|---:|
| servicio_citas.py | 10 | 24 | 240 |
| main.py | 3 | 5 | 15 |

Puntuación hotspot = número de cambios × suma de complejidad ciclomática.

El archivo servicio_citas.py concentra el mayor riesgo de mantenimiento.

### Bus factor

- Marta Ruiz: 8 commits.
- Óscar Lema: 2 commits.
- Concentración de cambios en Marta Ruiz: 80 %.

Existe un riesgo de dependencia de conocimiento en una única persona.

### Información adicional de SonarQube

- Seguridad: calificación E.
- Fiabilidad: calificación A.
- Mantenibilidad: calificación A.
- Dependencias: 11 riesgos, calificación C.
- Cobertura: no disponible con el análisis automático inicial.

La calificación general de mantenibilidad no sustituye al análisis de complejidad y seguridad.

La atribución concreta de la inyección SQL a una incidencia de SonarQube queda pendiente de verificar en el detalle de sus issues.

La columna v1.0.0 se actualizará con las mediciones reales en la Parte J.

## 13. Riesgos

| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Inyección SQL y exposición de datos médicos | Alta | Crítico | SQL parametrizado, Semgrep, pruebas y corrección urgente |
| Concentración del conocimiento en una persona | Alta | Alto | Documentación, ADR y revisión por compañeros |
| Complejidad del servicio heredado | Alta | Alto | Arquitectura hexagonal y pruebas de caracterización |
| Dependencias vulnerables | Media | Alto | Trivy, Dependabot y actualización de dependencias |
| Ausencia de cobertura inicial | Alta | Medio | Incorporar pruebas unitarias y de integración |

## 14. Mejora continua y revisión

El plan se revisará:

- En cada Pull Request que modifique controles de calidad.
- Al finalizar cada laboratorio.
- Cuando se identifiquen nuevos riesgos.
- Cuando cambien las dependencias o requisitos de seguridad.

El autor propondrá los cambios, el revisor comprobará su corrección y el Tech Lead supervisará las decisiones técnicas relevantes.

El historial de modificaciones quedará registrado mediante Git y Pull Requests.
