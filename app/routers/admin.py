from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app import crud
from app.config import PROJECT_NAME
from app.database import get_db

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")
BOOKING_STATUSES = {"待确认", "已确认", "服务中", "已完成", "已取消"}


def context(request: Request, **kwargs):
    return {"request": request, "project_name": PROJECT_NAME, **kwargs}


@router.get("", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    bookings = crud.get_bookings(db)
    packages = crud.get_packages(db)
    return templates.TemplateResponse(
        "admin/dashboard.html",
        context(
            request,
            booking_count=len(bookings),
            package_count=len(packages),
            pending_count=sum(1 for item in bookings if item.status == "待确认"),
            recent_bookings=bookings[:5],
        ),
    )


@router.get("/bookings", response_class=HTMLResponse)
def booking_manage(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "admin/bookings.html",
        context(request, bookings=crud.get_bookings(db)),
    )


@router.post("/bookings/{booking_id}/status")
def change_booking_status(
    booking_id: int,
    status: str = Form(...),
    db: Session = Depends(get_db),
):
    if status in BOOKING_STATUSES:
        crud.update_booking_status(db, booking_id, status)
    return RedirectResponse("/admin/bookings", status_code=303)
