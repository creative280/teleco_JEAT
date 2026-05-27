# Teleco JEAT Fullstack

Sistema administrativo para una empresa de telecomunicaciones. Incluye PostgreSQL, FastAPI, Flask, Bootstrap, Chart.js, HTML y JavaScript vanilla.

## Modulos

- Dashboard con KPIs, graficas y ultimos movimientos.
- CRUD de clientes.
- CRUD de planes.
- CRUD de vendedores.
- CRUD de contratos.
- CRUD de instalaciones.
- CRUD de facturas.
- CRUD de pagos.
- CRUD de tickets de soporte.
- API REST documentada con Swagger.
- Documentacion HTML profesional.

## Arquitectura

```text
Usuario -> Flask -> HTML/Bootstrap/JS -> FastAPI -> SQLAlchemy -> PostgreSQL
```

## Ejecucion con Docker

```bash
docker compose up --build
```

Luego abra:

- Frontend: http://localhost:5000
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Redoc: http://localhost:8000/redoc

## Base de datos

PostgreSQL se inicializa con:

- `database/schema.sql`: estructura, llaves, restricciones e indices.
- `database/seed.sql`: datos de prueba.
- `database/queries.sql`: consultas utiles para reportes y validacion.

Credenciales por defecto:

```text
Host: localhost
Puerto: 5432
Base de datos: teleco_jeat
Usuario: teleco_user
Clave: teleco_password
```

## Endpoints principales

```text
GET    /api/clientes/
POST   /api/clientes/
GET    /api/clientes/{id}
PUT    /api/clientes/{id}
DELETE /api/clientes/{id}

GET    /api/planes/
GET    /api/contratos/
GET    /api/facturas/
GET    /api/pagos/
GET    /api/tickets/

GET    /api/dashboard/kpis
GET    /api/dashboard/facturacion-mensual
GET    /api/dashboard/contratos-por-plan
GET    /api/dashboard/pagos-por-metodo
GET    /api/dashboard/tickets-por-estado
GET    /api/dashboard/ultimos
```

## Ejemplo de cliente

```json
{
  "nombres": "Carlos Andres",
  "apellidos": "Gomez Perez",
  "cedula": "1234567890",
  "telefono": "3001234567",
  "email": "carlos@example.com",
  "direccion": "Calle 10 # 20-30"
}
```

## Estructura

```text
teleco_JEAT/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── router_factory.py
│   │   └── routers/
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app.py
│   ├── templates/
│   ├── static/
│   ├── Dockerfile
│   └── requirements.txt
├── database/
├── docs/
├── docker-compose.yml
└── README.md
```

## Notas academicas

El proyecto evidencia separacion por capas, normalizacion relacional, API REST, consumo asincrono con JavaScript, UI responsive, documentacion tecnica y despliegue reproducible con contenedores.
