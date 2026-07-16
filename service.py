from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate):

    try:

        new_warehouse = models.Warehouse(
            **warehouse.model_dump()
        )

        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)

        return new_warehouse

    except Exception:

        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Create warehouse failed"
        )


def get_warehouse(db: Session, warehouse_id: int):

    warehouse = db.query(models.Warehouse).filter(
        models.Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:

        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse


def update_package(
    db: Session,
    package_id: int,
    package: schemas.PackageUpdate
):

    db_package = db.query(models.Package).filter(
        models.Package.id == package_id
    ).first()

    if db_package is None:

        raise HTTPException(
            status_code=404,
            detail="Package not found"
        )

    update_data = package.model_dump(
        exclude_unset=True
    )

    try:

        for key, value in update_data.items():
            setattr(db_package, key, value)

        db.commit()
        db.refresh(db_package)

        return db_package

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Update failed"
        )


def delete_waybill(db: Session, waybill_id: int):

    waybill = db.query(models.Waybill).filter(
        models.Waybill.id == waybill_id
    ).first()

    if waybill is None:

        raise HTTPException(
            status_code=404,
            detail="Waybill not found"
        )

    try:

        db.delete(waybill)
        db.commit()

        return {
            "message": "Delete success"
        }

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )