from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from order_api.db import get_db
from order_api.models import order ## Database model
from order_api.schemas import orderCreate, orderPatch, orderRead ## Pydantic models

router = APIRouter(prefix="/orders", tags=["orders API"]) # -> techicious.com/api/v1/tasks

@router.post("", response_model=orderRead, status_code=status.HTTP_201_CREATED)
def create_order(payload: orderCreate, db: Session = Depends(get_db)) -> order:
    new_order = order(**payload.model_dump()) # FORM FILLING -> TaskCreate (Pydantic model) to JSON (dict) to Task (SQLAlchemy model)
    db.add(new_order) ## -> SQL Query -> INSERT INTO tasks (title, description, priority, done) VALUES ("Hello I am Task Title", "Hello I am Task Description", "medium", 0);
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise ## -> Stops here and shows an error to the user
    db.refresh(new_order)
    return new_order

@router.get("", response_model=list[orderRead])
def list_orders( # -> GET /tasks?done=true&limit=20&offset=20
    limit: int = Query(default=20, ge=1, le=100), ## -> Used for Pagination, limit the number of results returned by the API
    offset: int = Query(default=0, ge=0), ## -> Used for Pagination, skip the first 'offset' number of results
    db: Session = Depends(get_db),
) -> list[orderRead]:
    stmt = select(order) # -> SQL Query -> SELECT * FROM orders order by id asc limit <limit> offset <offset>;
    return list(db.scalars(stmt.order_by(order.id.asc()).limit(limit).offset(offset)).all())

## UPDATE /tasks/{task_id} -> PATCH /tasks/{task_id}
@router.patch("/{order_id}", response_model=orderRead)
def patch_order(order_id: int, payload: orderPatch, db: Session = Depends(get_db)) -> order:
    db_order = db.get(order, order_id)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(db_order, field, value)
    db.commit()
    db.refresh(db_order)
    return db_order

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)) -> Response:
    db_order = db.get(order, order_id)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    db.delete(db_order)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)