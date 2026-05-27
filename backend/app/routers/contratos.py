from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Contrato,
    create_schema=schemas.ContratoCreate,
    update_schema=schemas.ContratoUpdate,
    output_schema=schemas.ContratoOut,
    tag="contratos",
)
