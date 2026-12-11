from fastapi import APIRouter

from app.api.v1.routes import (
    activity,
    auth,
    chat,
    documents,
    health,
    intelligence,
    password_reset,
    reminders,
)

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, tags=["authentication"])
api_router.include_router(documents.router, tags=["documents"])
api_router.include_router(chat.router, tags=["chat"])
api_router.include_router(activity.router, tags=["activity"])
api_router.include_router(intelligence.router, tags=["intelligence"])
api_router.include_router(reminders.router, tags=["reminders"])
api_router.include_router(password_reset.router, tags=["authentication"])
