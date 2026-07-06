from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, babies, records, vaccinations, reports, photos

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(babies.router, prefix="/babies", tags=["babies"])
api_router.include_router(records.router, prefix="/records", tags=["records"])
api_router.include_router(vaccinations.router, prefix="/vaccinations", tags=["vaccinations"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(photos.router, prefix="/photos", tags=["photos"])