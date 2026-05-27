from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ClienteBase(BaseModel):
    nombres: str = Field(..., max_length=100)
    apellidos: str = Field(..., max_length=100)
    cedula: str = Field(..., max_length=20)
    telefono: str | None = Field(None, max_length=20)
    email: EmailStr | None = None
    direccion: str | None = None


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nombres: str | None = Field(None, max_length=100)
    apellidos: str | None = Field(None, max_length=100)
    cedula: str | None = Field(None, max_length=20)
    telefono: str | None = Field(None, max_length=20)
    email: EmailStr | None = None
    direccion: str | None = None


class ClienteOut(ClienteBase, ORMModel):
    id_cliente: int
    fecha_registro: datetime


class VendedorBase(BaseModel):
    nombres: str = Field(..., max_length=100)
    apellidos: str = Field(..., max_length=100)
    telefono: str | None = Field(None, max_length=20)
    email: EmailStr | None = None
    fecha_ingreso: date | None = None


class VendedorCreate(VendedorBase):
    pass


class VendedorUpdate(BaseModel):
    nombres: str | None = Field(None, max_length=100)
    apellidos: str | None = Field(None, max_length=100)
    telefono: str | None = Field(None, max_length=20)
    email: EmailStr | None = None
    fecha_ingreso: date | None = None


class VendedorOut(VendedorBase, ORMModel):
    id_vendedor: int
    fecha_ingreso: date


class PlanBase(BaseModel):
    nombre_plan: str = Field(..., max_length=100)
    tipo_servicio: str = Field(..., max_length=20)
    velocidad_mbps: int = Field(0, ge=0)
    canales_tv: int = Field(0, ge=0)
    minutos: int = Field(0, ge=0)
    precio_mensual: Decimal = Field(..., gt=0)
    activo: bool = True


class PlanCreate(PlanBase):
    pass


class PlanUpdate(BaseModel):
    nombre_plan: str | None = Field(None, max_length=100)
    tipo_servicio: str | None = Field(None, max_length=20)
    velocidad_mbps: int | None = Field(None, ge=0)
    canales_tv: int | None = Field(None, ge=0)
    minutos: int | None = Field(None, ge=0)
    precio_mensual: Decimal | None = Field(None, gt=0)
    activo: bool | None = None


class PlanOut(PlanBase, ORMModel):
    id_plan: int


class ContratoBase(BaseModel):
    id_cliente: int
    id_plan: int
    id_vendedor: int
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    estado: str = Field("Activo", max_length=20)


class ContratoCreate(ContratoBase):
    pass


class ContratoUpdate(BaseModel):
    id_cliente: int | None = None
    id_plan: int | None = None
    id_vendedor: int | None = None
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    estado: str | None = Field(None, max_length=20)


class ContratoOut(ContratoBase, ORMModel):
    id_contrato: int
    fecha_inicio: date


class InstalacionBase(BaseModel):
    id_contrato: int
    fecha_programada: date
    fecha_instalacion: date | None = None
    tecnico: str = Field(..., max_length=100)
    estado: str = Field("Programada", max_length=20)


class InstalacionCreate(InstalacionBase):
    pass


class InstalacionUpdate(BaseModel):
    id_contrato: int | None = None
    fecha_programada: date | None = None
    fecha_instalacion: date | None = None
    tecnico: str | None = Field(None, max_length=100)
    estado: str | None = Field(None, max_length=20)


class InstalacionOut(InstalacionBase, ORMModel):
    id_instalacion: int


class FacturaBase(BaseModel):
    id_contrato: int
    fecha_factura: date | None = None
    fecha_vencimiento: date
    valor_total: Decimal = Field(..., ge=0)
    estado_pago: str = Field("Pendiente", max_length=20)


class FacturaCreate(FacturaBase):
    pass


class FacturaUpdate(BaseModel):
    id_contrato: int | None = None
    fecha_factura: date | None = None
    fecha_vencimiento: date | None = None
    valor_total: Decimal | None = Field(None, ge=0)
    estado_pago: str | None = Field(None, max_length=20)


class FacturaOut(FacturaBase, ORMModel):
    id_factura: int
    fecha_factura: date


class PagoBase(BaseModel):
    id_factura: int
    fecha_pago: datetime | None = None
    valor_pagado: Decimal = Field(..., gt=0)
    metodo_pago: str = Field(..., max_length=30)


class PagoCreate(PagoBase):
    pass


class PagoUpdate(BaseModel):
    id_factura: int | None = None
    fecha_pago: datetime | None = None
    valor_pagado: Decimal | None = Field(None, gt=0)
    metodo_pago: str | None = Field(None, max_length=30)


class PagoOut(PagoBase, ORMModel):
    id_pago: int
    fecha_pago: datetime


class TicketBase(BaseModel):
    id_cliente: int
    asunto: str = Field(..., max_length=200)
    descripcion: str
    estado: str = Field("Abierto", max_length=20)


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    id_cliente: int | None = None
    asunto: str | None = Field(None, max_length=200)
    descripcion: str | None = None
    estado: str | None = Field(None, max_length=20)


class TicketOut(TicketBase, ORMModel):
    id_ticket: int
    fecha_creacion: datetime
