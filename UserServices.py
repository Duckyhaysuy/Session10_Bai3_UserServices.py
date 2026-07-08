from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Session10.Bai3.models import InventoryModel
from Session10.Bai3.schemas import InventoryCreate


def add_warehouse_slip(warehouse: InventoryCreate, db: Session) -> InventoryModel:

    existing_record = (
        db.query(InventoryModel)
        .filter(InventoryModel.warehouse_code == warehouse.warehouse_code)
        .first()
    )


    if existing_record is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )


    new_warehouse_slip = InventoryModel(
        warehouse_code=warehouse.warehouse_code,
        location=warehouse.location
    )

    db.add(new_warehouse_slip)
    db.commit()
    db.refresh(new_warehouse_slip)

    return new_warehouse_slip
