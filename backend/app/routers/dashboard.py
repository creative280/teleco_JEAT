from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends
from sqlalchemy import desc, extract, func
from sqlalchemy.orm import Session

from app import models
from app.database import get_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


def money(value: Decimal | int | float | None) -> float:
    return float(value or 0)


@router.get("/kpis")
def get_kpis(db: Session = Depends(get_db)) -> dict:
    today = date.today()
    total_clientes = db.query(func.count(models.Cliente.id_cliente)).scalar() or 0
    contratos_activos = db.query(func.count(models.Contrato.id_contrato)).filter(models.Contrato.estado == "Activo").scalar() or 0
    facturacion_mes = (
        db.query(func.coalesce(func.sum(models.Factura.valor_total), 0))
        .filter(extract("year", models.Factura.fecha_factura) == today.year)
        .filter(extract("month", models.Factura.fecha_factura) == today.month)
        .scalar()
    )
    pagos_recibidos = db.query(func.coalesce(func.sum(models.Pago.valor_pagado), 0)).scalar()
    tickets_abiertos = (
        db.query(func.count(models.TicketSoporte.id_ticket))
        .filter(models.TicketSoporte.estado.in_(["Abierto", "En proceso"]))
        .scalar()
        or 0
    )
    return {
        "total_clientes": total_clientes,
        "contratos_activos": contratos_activos,
        "facturacion_mes": money(facturacion_mes),
        "pagos_recibidos": money(pagos_recibidos),
        "tickets_abiertos": tickets_abiertos,
    }


@router.get("/facturacion-mensual")
def get_facturacion_mensual(db: Session = Depends(get_db)) -> list[dict]:
    rows = (
        db.query(
            extract("month", models.Factura.fecha_factura).label("mes"),
            func.coalesce(func.sum(models.Factura.valor_total), 0).label("total"),
        )
        .group_by("mes")
        .order_by("mes")
        .all()
    )
    return [{"mes": int(row.mes), "total": money(row.total)} for row in rows]


@router.get("/contratos-por-plan")
def get_contratos_por_plan(db: Session = Depends(get_db)) -> list[dict]:
    rows = (
        db.query(models.Plan.nombre_plan, func.count(models.Contrato.id_contrato).label("cantidad"))
        .join(models.Contrato, models.Contrato.id_plan == models.Plan.id_plan)
        .group_by(models.Plan.nombre_plan)
        .order_by(desc("cantidad"))
        .all()
    )
    return [{"plan": row.nombre_plan, "cantidad": row.cantidad} for row in rows]


@router.get("/pagos-por-metodo")
def get_pagos_por_metodo(db: Session = Depends(get_db)) -> list[dict]:
    rows = (
        db.query(
            models.Pago.metodo_pago,
            func.count(models.Pago.id_pago).label("cantidad"),
            func.coalesce(func.sum(models.Pago.valor_pagado), 0).label("total"),
        )
        .group_by(models.Pago.metodo_pago)
        .order_by(desc("total"))
        .all()
    )
    return [{"metodo": row.metodo_pago, "cantidad": row.cantidad, "total": money(row.total)} for row in rows]


@router.get("/tickets-por-estado")
def get_tickets_por_estado(db: Session = Depends(get_db)) -> list[dict]:
    rows = (
        db.query(models.TicketSoporte.estado, func.count(models.TicketSoporte.id_ticket).label("cantidad"))
        .group_by(models.TicketSoporte.estado)
        .order_by(desc("cantidad"))
        .all()
    )
    return [{"estado": row.estado, "cantidad": row.cantidad} for row in rows]


@router.get("/ultimos")
def get_ultimos_movimientos(db: Session = Depends(get_db)) -> dict:
    contratos = (
        db.query(models.Contrato, models.Cliente, models.Plan)
        .join(models.Cliente, models.Cliente.id_cliente == models.Contrato.id_cliente)
        .join(models.Plan, models.Plan.id_plan == models.Contrato.id_plan)
        .order_by(desc(models.Contrato.id_contrato))
        .limit(5)
        .all()
    )
    facturas = (
        db.query(models.Factura)
        .order_by(desc(models.Factura.fecha_factura), desc(models.Factura.id_factura))
        .limit(5)
        .all()
    )
    tickets = (
        db.query(models.TicketSoporte, models.Cliente)
        .join(models.Cliente, models.Cliente.id_cliente == models.TicketSoporte.id_cliente)
        .order_by(desc(models.TicketSoporte.fecha_creacion))
        .limit(5)
        .all()
    )
    return {
        "contratos": [
            {
                "id": contrato.id_contrato,
                "cliente": f"{cliente.nombres} {cliente.apellidos}",
                "plan": plan.nombre_plan,
                "estado": contrato.estado,
                "fecha": contrato.fecha_inicio.isoformat(),
            }
            for contrato, cliente, plan in contratos
        ],
        "facturas": [
            {
                "id": factura.id_factura,
                "valor": money(factura.valor_total),
                "estado": factura.estado_pago,
                "fecha": factura.fecha_factura.isoformat(),
            }
            for factura in facturas
        ],
        "tickets": [
            {
                "id": ticket.id_ticket,
                "cliente": f"{cliente.nombres} {cliente.apellidos}",
                "asunto": ticket.asunto,
                "estado": ticket.estado,
                "fecha": ticket.fecha_creacion.isoformat(),
            }
            for ticket, cliente in tickets
        ],
    }
