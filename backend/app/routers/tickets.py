from app import models, schemas
from app.router_factory import create_crud_router

router = create_crud_router(
    model=models.TicketSoporte,
    create_schema=schemas.TicketCreate,
    update_schema=schemas.TicketUpdate,
    output_schema=schemas.TicketOut,
    tag="tickets",
)
