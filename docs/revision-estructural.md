# Revisión estructural — Lab 2 — E056

## F.1 Revisión propia (borrador para verificar)

| Principio | Línea | Gravedad | Comentario y propuesta |
|---|---|---|---|
| SRP | 29–202 | Alta | issue (blocking): ServicioCitas concentra demasiadas responsabilidades. Separar las reglas de negocio, persistencia y notificaciones. |
| DIP | 30–38 | Alta | issue (blocking): el servicio crea directamente sus dependencias. Introducir puertos e inyección de dependencias. |
| OCP | 15, 88–91 | Media | suggestion: centralizar las duraciones de las citas para evitar modificaciones en varios lugares. |
| DRY | 121–133, 163–174 | Media | suggestion: existen operaciones SMTP repetidas. Extraer un adaptador de notificaciones. |

## F.3 Auditoría de la IA

Clasificaciones preliminares pendientes de comprobación personal.

| Comentario de IA | Clasificación propuesta | Justificación y evidencia que comprobar |
|---|---|---|
| 1. Responsabilidad única | Correcto | La clase reúne validaciones, consultas SQL y envío de mensajes. Líneas 29–202. |
| 2. Inversión de dependencias | Correcto | El constructor crea el motor SQLAlchemy directamente. Líneas 30–38. |
| 3. Duraciones duplicadas | Correcto | Las duraciones aparecen en el diccionario DURACIONES y en la lógica de reservar. |
| 4. Dependencia de FastAPI | Correcto | Las reglas lanzan HTTPException directamente. Líneas 70–87. |
| 5. Código SMTP repetido | Correcto | Comparar el envío de notificaciones de reservar y cancelar. |
| 6. Dependencia del reloj | Correcto | Las comprobaciones temporales utilizan datetime.now(). |
| 7. Solapamiento de citas | Correcto | Contrastar con test_solapamiento_comportamiento_heredado y la evidencia E6. |
| 12. Clases de datos adicionales | Discutible | El tipado puede mejorar la mantenibilidad, pero añadir nuevas clases también incrementa la complejidad. Valorar si resulta necesario. |

## Comparación de ambas revisiones

### Coincidencias

Comparar los problemas detectados personalmente con los señalados por ChatGPT.

### Aportaciones adicionales de la IA

Valorar las observaciones sobre gestión de recursos SMTP, eficiencia de consultas y testabilidad del reloj.

### Seguridad

La revisión se realizó después de corregir la vulnerabilidad
SQL. Las evidencias E7a y E7b permiten contrastar el resultado
antes y después de la corrección.

### Limitaciones de la IA

La revisión estática no garantiza que todas las propuestas
sean necesarias ni que mantengan el comportamiento original.
Es necesario contrastarlas con el código y las pruebas.

### Conclusión personal

[Explicar qué descubriste al comparar las revisiones, qué
comentarios consideras más útiles y cuánto tiempo te habría
costado comprobarlos sin las pruebas de caracterización.]
