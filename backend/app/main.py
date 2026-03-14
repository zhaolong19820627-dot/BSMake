from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.routes import (
    auth,
    document,
    knowledge_base,
    outline,
    project,
    prompt_template,
    risk,
    section,
    tender,
)
from app.core.config import get_settings
from app.core.security import get_password_hash
from app.db.database import SessionLocal, engine
from app.models.base import Base
from app.models.user import User
from app.services.prompt_service import PromptTemplateService

settings = get_settings()

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    with engine.begin() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        PromptTemplateService(db).ensure_defaults()
        if not db.query(User).filter(User.email == "admin@example.com").first():
            db.add(
                User(
                    email="admin@example.com",
                    full_name="System Admin",
                    hashed_password=get_password_hash("123456"),
                    role="admin",
                    team_name="default-team",
                )
            )
            db.commit()
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(project.router, prefix=settings.api_prefix)
app.include_router(tender.router, prefix=settings.api_prefix)
app.include_router(outline.router, prefix=settings.api_prefix)
app.include_router(section.router, prefix=settings.api_prefix)
app.include_router(risk.router, prefix=settings.api_prefix)
app.include_router(document.router, prefix=settings.api_prefix)
app.include_router(prompt_template.router, prefix=settings.api_prefix)
app.include_router(knowledge_base.router, prefix=settings.api_prefix)
