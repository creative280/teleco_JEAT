from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Pago,
    create_schema=schemas.PagoCreate,
    update_schema=schemas.PagoUpdate,
    output_schema=schemas.PagoOut,
    tag="pagos",
)
