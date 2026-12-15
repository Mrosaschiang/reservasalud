ChatGPT | 15/12/2026 | Revisión mediante chat

Revisión de código: servicio_citas.py
Herramienta: ChatGPT
Fecha: 15/12/2026
Modalidad: revisión estática mediante chat
Versión: código posterior a la corrección SQL.
Nº	Líneas	Principio o regla	Gravedad	Problema y propuesta
1	29–202	SRP — Responsabilidad única	Alta	ServicioCitas concentra validación, persistencia, asignación de profesionales y notificaciones. Separar estas responsabilidades en dominio, casos de uso y adaptadores.
2	30–38, 131–133	DIP — Inversión de dependencias	Alta	El servicio crea directamente sus dependencias de PostgreSQL y SMTP. Introducir puertos e inyección de dependencias para permitir su sustitución.
3	15, 88–91	OCP — Abierto/cerrado	Media	Las duraciones están definidas en dos lugares. Utilizar DURACIONES como única fuente de verdad.
4	70–87, 149–158	Separación de capas	Media	Las reglas de negocio lanzan excepciones específicas de FastAPI. Crear excepciones propias del dominio y traducirlas a respuestas HTTP en el adaptador de entrada.
5	121–133, 163–174	DRY — No repetir código	Media	Se repite la preparación y el envío de notificaciones SMTP. Extraer un adaptador de notificaciones reutilizable.
6	80, 153–155	Testabilidad	Media	El uso directo de datetime.now() dificulta las pruebas deterministas. Introducir un puerto de reloj con una implementación real y otra fija para pruebas.
7	99–111	Correctitud funcional	Alta	La disponibilidad únicamente comprueba coincidencias en la hora de inicio, no intervalos completos. Registrar este comportamiento heredado y plantear una corrección independiente de la refactorización.
8	131–133, 172–174	Gestión de recursos	Media	Si el envío SMTP falla, podría no ejecutarse quit(). Utilizar un gestor de contexto o garantizar la limpieza del recurso.
9	176–185	Seguridad y privacidad	Alta	Este método no verifica por sí mismo la autorización del solicitante. Comprobar si existe ese control en el adaptador HTTP e incorporar pruebas de autorización cuando corresponda.
10	187–191	Eficiencia de persistencia	Media	Se realiza una consulta adicional por cada cita recuperada, patrón N+1. Considerar una consulta con JOIN para recuperar los nombres de los profesionales.
11	78–79	Ruff B904	Baja	Se lanza una excepción dentro de un bloque except sin especificar su encadenamiento. Utilizar raise ... from exc o from None, según corresponda.
12	67, 143, 176	Tipado y legibilidad	Baja	Los métodos públicos carecen de anotaciones de tipos. Considerar clases de datos tipadas para representar solicitudes y respuestas, valorando el coste de añadir abstracciones.
13	93–119, 121–133	Consistencia de operaciones	Media	La reserva se persiste antes de enviar la notificación. Si SMTP falla, la cita puede existir aunque el aviso no se haya enviado. Definir una política explícita para gestionar errores de notificación.
Valoración de seguridad
La consulta parametrizada de las líneas 179–185 corrige el problema SQL previamente identificado. Se dispone de una prueba de regresión superada, pero esto no garantiza por sí solo la seguridad completa de la aplicación.
Recomendación final
Se recomienda abordar la refactorización mediante arquitectura hexagonal, manteniendo las 38 pruebas de caracterización en verde y añadiendo pruebas unitarias con dobles de repositorio, reloj y notificador.

La revisión se basa en inspección estática del archivo proporcionado y en los resultados de ejecución compartidos. Las recomendaciones adicionales deben contrastarse antes de implementarlas.

Progreso estimado del laboratorio: 67 %. Esta revisión será la evidencia E8. Falta guardarla y realizar tu auditoría de sus comentarios. 
