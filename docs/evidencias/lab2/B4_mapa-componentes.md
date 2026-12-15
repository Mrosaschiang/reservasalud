# B.4 — Mapa de componentes ReservaSalud

```mermaid
flowchart TD
    A[Navegador / curl] --> B[main.py]
    B --> C[ServicioCitas]
    C -->|SQLAlchemy| D[(PostgreSQL)]
    C -->|SMTP| E[Mailpit]
    C -->|datetime.now| F[Reloj del sistema]
```
