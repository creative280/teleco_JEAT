from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Instalacion,
    create_schema=schemas.InstalacionCreate,
    update_schema=schemas.InstalacionUpdate,
    output_schema=schemas.InstalacionOut,
    tag="instalaciones",
)
