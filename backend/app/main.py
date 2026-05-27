from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import clientes, contratos, dashboard, facturas, instalaciones, pagos, planes, tickets, vendedores

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Teleco JEAT API",
    description="API REST para gestion de clientes, contratos, planes, facturacion, pagos y soporte.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_PREFIX = "/api"

app.include_router(clientes.router, prefix=API_PREFIX)
app.include_router(vendedores.router, prefix=API_PREFIX)
app.include_router(planes.router, prefix=API_PREFIX)
app.include_router(contratos.router, prefix=API_PREFIX)
app.include_router(instalaciones.router, prefix=API_PREFIX)
app.include_router(facturas.router, prefix=API_PREFIX)
app.include_router(pagos.router, prefix=API_PREFIX)
app.include_router(tickets.router, prefix=API_PREFIX)
app.include_router(dashboard.router, prefix=API_PREFIX)


@app.get("/")
def root() -> dict:
    return {
        "sistema": "Teleco JEAT",
        "estado": "API funcionando",
        "documentacion": "/docs",
    }


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
