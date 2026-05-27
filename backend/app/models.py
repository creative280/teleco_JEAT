from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id_cliente: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombres: Mapped[str] = mapped_column(String(100), nullable=False)
    apellidos: Mapped[str] = mapped_column(String(100), nullable=False)
    cedula: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    telefono: Mapped[str | None] = mapped_column(String(20))
    email: Mapped[str | None] = mapped_column(String(120), unique=True)
    direccion: Mapped[str | None] = mapped_column(Text)
    fecha_registro: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())

    contratos: Mapped[list["Contrato"]] = relationship(back_populates="cliente")
    tickets: Mapped[list["TicketSoporte"]] = relationship(back_populates="cliente")


class Vendedor(Base):
    __tablename__ = "vendedores"

    id_vendedor: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombres: Mapped[str] = mapped_column(String(100), nullable=False)
    apellidos: Mapped[str] = mapped_column(String(100), nullable=False)
    telefono: Mapped[str | None] = mapped_column(String(20))
    email: Mapped[str | None] = mapped_column(String(120), unique=True)
    fecha_ingreso: Mapped[Date] = mapped_column(Date, server_default=func.current_date())

    contratos: Mapped[list["Contrato"]] = relationship(back_populates="vendedor")


class Plan(Base):
    __tablename__ = "planes"

    id_plan: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre_plan: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    tipo_servicio: Mapped[str] = mapped_column(String(20), nullable=False)
    velocidad_mbps: Mapped[int] = mapped_column(Integer, default=0)
    canales_tv: Mapped[int] = mapped_column(Integer, default=0)
    minutos: Mapped[int] = mapped_column(Integer, default=0)
    precio_mensual: Mapped[Numeric] = mapped_column(Numeric(12, 2), nullable=False)
    activo: Mapped[bool] = mapped_column(Boolean, default=True)

    contratos: Mapped[list["Contrato"]] = relationship(back_populates="plan")


class Contrato(Base):
    __tablename__ = "contratos"

    id_contrato: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_cliente: Mapped[int] = mapped_column(ForeignKey("clientes.id_cliente"), nullable=False)
    id_plan: Mapped[int] = mapped_column(ForeignKey("planes.id_plan"), nullable=False)
    id_vendedor: Mapped[int] = mapped_column(ForeignKey("vendedores.id_vendedor"), nullable=False)
    fecha_inicio: Mapped[Date] = mapped_column(Date, server_default=func.current_date())
    fecha_fin: Mapped[Date | None] = mapped_column(Date)
    estado: Mapped[str] = mapped_column(String(20), default="Activo")

    cliente: Mapped[Cliente] = relationship(back_populates="contratos")
    plan: Mapped[Plan] = relationship(back_populates="contratos")
    vendedor: Mapped[Vendedor] = relationship(back_populates="contratos")
    instalaciones: Mapped[list["Instalacion"]] = relationship(back_populates="contrato")
    facturas: Mapped[list["Factura"]] = relationship(back_populates="contrato")


class Instalacion(Base):
    __tablename__ = "instalaciones"

    id_instalacion: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_contrato: Mapped[int] = mapped_column(ForeignKey("contratos.id_contrato"), nullable=False)
    fecha_programada: Mapped[Date] = mapped_column(Date, nullable=False)
    fecha_instalacion: Mapped[Date | None] = mapped_column(Date)
    tecnico: Mapped[str] = mapped_column(String(100), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), default="Programada")

    contrato: Mapped[Contrato] = relationship(back_populates="instalaciones")


class Factura(Base):
    __tablename__ = "facturas"

    id_factura: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_contrato: Mapped[int] = mapped_column(ForeignKey("contratos.id_contrato"), nullable=False)
    fecha_factura: Mapped[Date] = mapped_column(Date, server_default=func.current_date())
    fecha_vencimiento: Mapped[Date] = mapped_column(Date, nullable=False)
    valor_total: Mapped[Numeric] = mapped_column(Numeric(12, 2), nullable=False)
    estado_pago: Mapped[str] = mapped_column(String(20), default="Pendiente")

    contrato: Mapped[Contrato] = relationship(back_populates="facturas")
    pagos: Mapped[list["Pago"]] = relationship(back_populates="factura")


class Pago(Base):
    __tablename__ = "pagos"

    id_pago: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_factura: Mapped[int] = mapped_column(ForeignKey("facturas.id_factura"), nullable=False)
    fecha_pago: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())
    valor_pagado: Mapped[Numeric] = mapped_column(Numeric(12, 2), nullable=False)
    metodo_pago: Mapped[str] = mapped_column(String(30), nullable=False)

    factura: Mapped[Factura] = relationship(back_populates="pagos")


class TicketSoporte(Base):
    __tablename__ = "tickets_soporte"

    id_ticket: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_cliente: Mapped[int] = mapped_column(ForeignKey("clientes.id_cliente"), nullable=False)
    asunto: Mapped[str] = mapped_column(String(200), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=False)
    fecha_creacion: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())
    estado: Mapped[str] = mapped_column(String(20), default="Abierto")

    cliente: Mapped[Cliente] = relationship(back_populates="tickets")


Plan.__table_args__ = (
    CheckConstraint("precio_mensual > 0", name="ck_planes_precio_positivo"),
    CheckConstraint("velocidad_mbps >= 0", name="ck_planes_velocidad_no_negativa"),
    CheckConstraint("canales_tv >= 0", name="ck_planes_canales_no_negativo"),
    CheckConstraint("minutos >= 0", name="ck_planes_minutos_no_negativo"),
)
