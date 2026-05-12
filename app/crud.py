from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models
from app.schemas import BookingCreate


def get_categories(db: Session):
    statement = (
        select(models.ServiceCategory)
        .where(models.ServiceCategory.is_active.is_(True))
        .order_by(models.ServiceCategory.sort_order, models.ServiceCategory.id)
    )
    return db.scalars(statement).all()


def get_packages(db: Session):
    statement = (
        select(models.ServicePackage)
        .where(models.ServicePackage.is_active.is_(True))
        .order_by(models.ServicePackage.is_recommended.desc(), models.ServicePackage.price)
    )
    return db.scalars(statement).all()


def get_recommended_packages(db: Session):
    statement = (
        select(models.ServicePackage)
        .where(
            models.ServicePackage.is_active.is_(True),
            models.ServicePackage.is_recommended.is_(True),
        )
        .order_by(models.ServicePackage.price)
    )
    return db.scalars(statement).all()


def get_package(db: Session, package_id: int):
    return db.get(models.ServicePackage, package_id)


def create_booking(db: Session, payload: BookingCreate):
    package = get_package(db, payload.package_id)
    if package is None or not package.is_active:
        raise ValueError("选择的套餐不存在")

    customer = models.Customer(
        name=payload.customer_name,
        phone=payload.phone,
        car_plate=payload.car_plate,
        car_model=payload.car_model,
    )
    db.add(customer)
    db.flush()

    booking = models.Booking(
        customer_id=customer.id,
        package_id=payload.package_id,
        booking_time=payload.booking_time,
        remark=payload.remark,
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_bookings(db: Session):
    statement = select(models.Booking).order_by(models.Booking.created_at.desc())
    return db.scalars(statement).all()


def update_booking_status(db: Session, booking_id: int, status: str):
    booking = db.get(models.Booking, booking_id)
    if booking is None:
        return None
    booking.status = status
    db.commit()
    db.refresh(booking)
    return booking
