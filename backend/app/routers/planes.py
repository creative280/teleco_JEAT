from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.Plan,
    create_schema=schemas.PlanCreate,
    update_schema=schemas.PlanUpdate,
    output_schema=schemas.PlanOut,
    tag="planes",
)
