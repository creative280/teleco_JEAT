import os

from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()

app = Flask(__name__)

API_BASE_URL = os.getenv("PUBLIC_API_URL", "http://localhost:8000")

ENTITY_CONFIGS = {
    "clientes": {
        "title": "Clientes",
        "endpoint": "clientes",
        "idField": "id_cliente",
        "columns": ["id_cliente", "nombres", "apellidos", "cedula", "telefono", "email", "direccion"],
        "fields": [
            {"name": "nombres", "label": "Nombres", "type": "text", "required": True},
            {"name": "apellidos", "label": "Apellidos", "type": "text", "required": True},
            {"name": "cedula", "label": "Cedula", "type": "text", "required": True},
            {"name": "telefono", "label": "Telefono", "type": "text"},
            {"name": "email", "label": "Email", "type": "email"},
            {"name": "direccion", "label": "Direccion", "type": "textarea"},
        ],
    },
    "planes": {
        "title": "Planes",
        "endpoint": "planes",
        "idField": "id_plan",
        "columns": ["id_plan", "nombre_plan", "tipo_servicio", "velocidad_mbps", "canales_tv", "minutos", "precio_mensual", "activo"],
        "fields": [
            {"name": "nombre_plan", "label": "Nombre del plan", "type": "text", "required": True},
            {"name": "tipo_servicio", "label": "Tipo de servicio", "type": "select", "required": True, "options": ["Internet", "Television", "Telefonia", "Duo", "Triple Play"]},
            {"name": "velocidad_mbps", "label": "Velocidad Mbps", "type": "number"},
            {"name": "canales_tv", "label": "Canales TV", "type": "number"},
            {"name": "minutos", "label": "Minutos", "type": "number"},
            {"name": "precio_mensual", "label": "Precio mensual", "type": "number", "required": True},
            {"name": "activo", "label": "Activo", "type": "checkbox"},
        ],
    },
    "vendedores": {
        "title": "Vendedores",
        "endpoint": "vendedores",
        "idField": "id_vendedor",
        "columns": ["id_vendedor", "nombres", "apellidos", "telefono", "email", "fecha_ingreso"],
        "fields": [
            {"name": "nombres", "label": "Nombres", "type": "text", "required": True},
            {"name": "apellidos", "label": "Apellidos", "type": "text", "required": True},
            {"name": "telefono", "label": "Telefono", "type": "text"},
            {"name": "email", "label": "Email", "type": "email"},
            {"name": "fecha_ingreso", "label": "Fecha ingreso", "type": "date"},
        ],
    },
    "contratos": {
        "title": "Contratos",
        "endpoint": "contratos",
        "idField": "id_contrato",
        "columns": ["id_contrato", "id_cliente", "id_plan", "id_vendedor", "fecha_inicio", "fecha_fin", "estado"],
        "fields": [
            {"name": "id_cliente", "label": "ID Cliente", "type": "number", "required": True},
            {"name": "id_plan", "label": "ID Plan", "type": "number", "required": True},
            {"name": "id_vendedor", "label": "ID Vendedor", "type": "number", "required": True},
            {"name": "fecha_inicio", "label": "Fecha inicio", "type": "date"},
            {"name": "fecha_fin", "label": "Fecha fin", "type": "date"},
            {"name": "estado", "label": "Estado", "type": "select", "options": ["Activo", "Suspendido", "Cancelado", "Finalizado"]},
        ],
    },
    "instalaciones": {
        "title": "Instalaciones",
        "endpoint": "instalaciones",
        "idField": "id_instalacion",
        "columns": ["id_instalacion", "id_contrato", "fecha_programada", "fecha_instalacion", "tecnico", "estado"],
        "fields": [
            {"name": "id_contrato", "label": "ID Contrato", "type": "number", "required": True},
            {"name": "fecha_programada", "label": "Fecha programada", "type": "date", "required": True},
            {"name": "fecha_instalacion", "label": "Fecha instalacion", "type": "date"},
            {"name": "tecnico", "label": "Tecnico", "type": "text", "required": True},
            {"name": "estado", "label": "Estado", "type": "select", "options": ["Programada", "En proceso", "Instalada", "Reprogramada", "Cancelada"]},
        ],
    },
    "facturas": {
        "title": "Facturas",
        "endpoint": "facturas",
        "idField": "id_factura",
        "columns": ["id_factura", "id_contrato", "fecha_factura", "fecha_vencimiento", "valor_total", "estado_pago"],
        "fields": [
            {"name": "id_contrato", "label": "ID Contrato", "type": "number", "required": True},
            {"name": "fecha_factura", "label": "Fecha factura", "type": "date"},
            {"name": "fecha_vencimiento", "label": "Fecha vencimiento", "type": "date", "required": True},
            {"name": "valor_total", "label": "Valor total", "type": "number", "required": True},
            {"name": "estado_pago", "label": "Estado pago", "type": "select", "options": ["Pendiente", "Pagada", "Vencida", "Anulada"]},
        ],
    },
    "pagos": {
        "title": "Pagos",
        "endpoint": "pagos",
        "idField": "id_pago",
        "columns": ["id_pago", "id_factura", "fecha_pago", "valor_pagado", "metodo_pago"],
        "fields": [
            {"name": "id_factura", "label": "ID Factura", "type": "number", "required": True},
            {"name": "fecha_pago", "label": "Fecha pago", "type": "datetime-local"},
            {"name": "valor_pagado", "label": "Valor pagado", "type": "number", "required": True},
            {"name": "metodo_pago", "label": "Metodo pago", "type": "select", "required": True, "options": ["Efectivo", "Transferencia", "Tarjeta", "PSE", "Nequi", "Daviplata"]},
        ],
    },
    "tickets": {
        "title": "Tickets de Soporte",
        "endpoint": "tickets",
        "idField": "id_ticket",
        "columns": ["id_ticket", "id_cliente", "asunto", "descripcion", "fecha_creacion", "estado"],
        "fields": [
            {"name": "id_cliente", "label": "ID Cliente", "type": "number", "required": True},
            {"name": "asunto", "label": "Asunto", "type": "text", "required": True},
            {"name": "descripcion", "label": "Descripcion", "type": "textarea", "required": True},
            {"name": "estado", "label": "Estado", "type": "select", "options": ["Abierto", "En proceso", "Cerrado", "Cancelado"]},
        ],
    },
}


@app.context_processor
def inject_globals() -> dict:
    return {"api_base_url": API_BASE_URL, "entities": ENTITY_CONFIGS}


@app.route("/")
def dashboard():
    return render_template("index.html", active="dashboard")


@app.route("/<entity>")
def entity_page(entity: str):
    if entity == "documentacion":
        return render_template("documentacion.html", active="documentacion")
    config = ENTITY_CONFIGS.get(entity)
    if not config:
        return render_template("404.html"), 404
    return render_template("crud.html", active=entity, config=config)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
