from pydantic import BaseModel, Field


class CategoryOut(BaseModel):
    id: int
    name: str
    description: str
    sort_order: int

    model_config = {"from_attributes": True}


class PackageOut(BaseModel):
    id: int
    category_id: int
    name: str
    level: str
    price: float
    duration_minutes: int
    car_type: str
    description: str
    is_recommended: bool

    model_config = {"from_attributes": True}


class BookingCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=50)
    phone: str = Field(min_length=6, max_length=30)
    car_plate: str = Field(default="", max_length=30)
    car_model: str = Field(default="", max_length=80)
    package_id: int
    booking_time: str = Field(min_length=5, max_length=40)
    remark: str = Field(default="", max_length=500)


class BookingOut(BaseModel):
    id: int
    booking_time: str
    status: str
    remark: str

    model_config = {"from_attributes": True}
