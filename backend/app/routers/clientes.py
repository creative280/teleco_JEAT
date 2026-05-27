from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Cliente,
    create_schema=schemas.ClienteCreate,
    update_schema=schemas.ClienteUpdate,
    output_schema=schemas.ClienteOut,
    tag="clientes",
)
