from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db


def create_crud_router(
    *,
    model: type,
    create_schema: type[BaseModel],
    update_schema: type[BaseModel],
    output_schema: type[BaseModel],
    tag: str,
) -> APIRouter:
    router = APIRouter(prefix=f"/{tag}", tags=[tag.capitalize()])

    @router.get("/", response_model=list[output_schema])
    def list_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> list[Any]:
        return db.query(model).offset(skip).limit(limit).all()

    @router.post("/", response_model=output_schema, status_code=status.HTTP_201_CREATED)
    def create_item(payload: create_schema, db: Session = Depends(get_db)) -> Any:
        item = model(**payload.model_dump(exclude_none=True))
        db.add(item)
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            raise HTTPException(status_code=400, detail="No se pudo guardar el registro. Verifique claves foraneas o datos duplicados.") from exc
        db.refresh(item)
        return item

    @router.get("/{item_id}", response_model=output_schema)
    def get_item(item_id: int, db: Session = Depends(get_db)) -> Any:
        item = db.get(model, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Registro no encontrado.")
        return item

    @router.put("/{item_id}", response_model=output_schema)
    def update_item(item_id: int, payload: update_schema, db: Session = Depends(get_db)) -> Any:
        item = db.get(model, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Registro no encontrado.")
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(item, field, value)
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            raise HTTPException(status_code=400, detail="No se pudo actualizar el registro. Verifique claves foraneas o datos duplicados.") from exc
        db.refresh(item)
        return item

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int, db: Session = Depends(get_db)) -> None:
        item = db.get(model, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Registro no encontrado.")
        db.delete(item)
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            raise HTTPException(status_code=400, detail="No se pudo eliminar porque el registro tiene dependencias.") from exc

    return router
