import json
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.project import Project
from app.models.tender_file import TenderFile
from app.models.user import User
from app.services.storage_service import StorageService
from app.services.tender_parser import TenderParserService

router = APIRouter(prefix="/tender", tags=["tender"])


@router.post("/parse")
async def parse_tender(
    project_id: int = Form(...),
    provider: str = Form("openai"),
    model: str = Form("gpt-4o-mini"),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == user.id)
        .first()
    )
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    data = await file.read()
    extension = Path(file.filename).suffix.replace(".", "").lower()
    parser = TenderParserService()
    extracted_text = parser.extract_text(data, extension)
    parsed = parser.parse_tender(extracted_text, provider=provider, model=model)

    object_key = StorageService().upload_bytes(
        file.filename, data, file.content_type or "application/octet-stream"
    )
    tender_file = TenderFile(
        project_id=project.id,
        file_name=file.filename,
        file_type=extension,
        object_key=object_key,
        extracted_text=extracted_text[:200000],
    )
    project.parsed_result = json.dumps(parsed, ensure_ascii=False)
    project.status = "parsed"

    db.add(tender_file)
    db.commit()

    return {"project_id": project.id, "parsed_result": parsed}
