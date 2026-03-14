from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.services.rag_service import RagService
from app.services.storage_service import StorageService
from app.services.tender_parser import TenderParserService

router = APIRouter(prefix="/kb", tags=["knowledge-base"])


@router.post("/upload")
async def upload_kb_file(
    title: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    data = await file.read()
    extension = Path(file.filename).suffix.replace(".", "")
    content = TenderParserService().extract_text(data, extension)
    object_key = StorageService().upload_bytes(
        file.filename, data, file.content_type or "application/octet-stream"
    )
    RagService(db).add_document(
        user.id, user.team_name or "default-team", title, content, object_key=object_key
    )
    return {"ok": True}
