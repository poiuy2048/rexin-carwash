from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import BASE_DIR, PROJECT_NAME
from app.routers import admin, api, pages
from app.seed import seed_data

app = FastAPI(title=PROJECT_NAME)
app.mount("/static", StaticFiles(directory=BASE_DIR / "app" / "static"), name="static")

app.include_router(pages.router)
app.include_router(api.router)
app.include_router(admin.router)


@app.on_event("startup")
def startup():
    seed_data()
