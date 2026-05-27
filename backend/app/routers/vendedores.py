from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Vendedor,
    create_schema=schemas.VendedorCreate,
    update_schema=schemas.VendedorUpdate,
    output_schema=schemas.VendedorOut,
    tag="vendedores",
)
