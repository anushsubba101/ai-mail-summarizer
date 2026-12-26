from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.api.routes.auth import router as auth_router
from app.api.routes.emails import router as email_router


app = FastAPI(
    title=settings.app_name
)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.session_secret
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Mail Summarizer API is running"
    }


app.include_router(auth_router)
app.include_router(email_router)