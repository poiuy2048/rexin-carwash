from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import BookingCreate, BookingOut, CategoryOut, PackageOut

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)


@router.get("/packages", response_model=list[PackageOut])
def list_packages(db: Session = Depends(get_db)):
    return crud.get_packages(db)


@router.get("/packages/{package_id}", response_model=PackageOut)
def package_detail(package_id: int, db: Session = Depends(get_db)):
    package = crud.get_package(db, package_id)
    if package is None:
        raise HTTPException(status_code=404, detail="套餐不存在")
    return package


@router.post("/bookings", response_model=BookingOut)
def create_booking(payload: BookingCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_booking(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
