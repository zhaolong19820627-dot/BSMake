from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.database import get_db
from app.models.prompt_template import PromptTemplate
from app.schemas.prompt_template import PromptTemplateIn, PromptTemplateOut
from app.services.prompt_service import PromptTemplateService

router = APIRouter(prefix="/prompt", tags=["prompt"])


@router.get("/list", response_model=list[PromptTemplateOut])
def list_prompt_templates(db: Session = Depends(get_db), _=Depends(require_admin)):
    PromptTemplateService(db).ensure_defaults()
    return db.query(PromptTemplate).order_by(PromptTemplate.id).all()


@router.post("/save", response_model=PromptTemplateOut)
def save_prompt(
    payload: PromptTemplateIn, db: Session = Depends(get_db), _=Depends(require_admin)
):
    item = db.query(PromptTemplate).filter(PromptTemplate.name == payload.name).first()
    if not item:
        item = PromptTemplate(**payload.model_dump())
        db.add(item)
    else:
        for key, value in payload.model_dump().items():
            setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item
