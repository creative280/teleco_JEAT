from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Factura,
    create_schema=schemas.FacturaCreate,
    update_schema=schemas.FacturaUpdate,
    output_schema=schemas.FacturaOut,
    tag="facturas",
)
