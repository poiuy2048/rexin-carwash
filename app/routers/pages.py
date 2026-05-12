from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app import crud
from app.config import BASE_DIR, PROJECT_NAME
from app.database import get_db
from app.models import Booking
from app.schemas import BookingCreate

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory=BASE_DIR / "app" / "templates")


def context(request: Request, **kwargs):
    return {"request": request, "project_name": PROJECT_NAME, **kwargs}


@router.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "index.html",
        context(
            request,
            categories=crud.get_categories(db),
            packages=crud.get_recommended_packages(db),
        ),
    )


@router.get("/services", response_class=HTMLResponse)
def services(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "services.html",
        context(request, categories=crud.get_categories(db)),
    )


@router.get("/packages", response_class=HTMLResponse)
def packages(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "packages.html",
        context(request, packages=crud.get_packages(db)),
    )


@router.get("/packages/{package_id}", response_class=HTMLResponse)
def package_detail(package_id: int, request: Request, db: Session = Depends(get_db)):
    package = crud.get_package(db, package_id)
    if package is None or not package.is_active:
        raise HTTPException(status_code=404, detail="套餐不存在")
    return templates.TemplateResponse("package_detail.html", context(request, package=package))


@router.get("/booking", response_class=HTMLResponse)
def booking_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "booking.html",
        context(request, packages=crud.get_packages(db), error=None),
    )


@router.post("/booking", response_class=HTMLResponse)
def submit_booking(
    request: Request,
    customer_name: str = Form(...),
    phone: str = Form(...),
    car_plate: str = Form(""),
    car_model: str = Form(""),
    package_id: int = Form(...),
    booking_time: str = Form(...),
    remark: str = Form(""),
    db: Session = Depends(get_db),
):
    try:
        payload = BookingCreate(
            customer_name=customer_name,
            phone=phone,
            car_plate=car_plate,
            car_model=car_model,
            package_id=package_id,
            booking_time=booking_time,
            remark=remark,
        )
        booking = crud.create_booking(db, payload)
    except (ValueError, ValidationError) as exc:
        return templates.TemplateResponse(
            "booking.html",
            context(request, packages=crud.get_packages(db), error="预约信息填写不完整或格式不正确，请检查后重新提交。"),
            status_code=400,
        )
    return RedirectResponse(f"/booking/success/{booking.id}", status_code=303)


@router.get("/booking/success/{booking_id}", response_class=HTMLResponse)
def booking_success(booking_id: int, request: Request, db: Session = Depends(get_db)):
    booking = db.get(Booking, booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="预约不存在")
    return templates.TemplateResponse("booking_success.html", context(request, booking=booking))
