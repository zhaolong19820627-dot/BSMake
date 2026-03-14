from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.document import Document
from app.models.project import Project
from app.models.section import Section
from app.models.user import User
from app.schemas.document import ExportRequest
from app.services.document_service import DocumentService
from app.services.storage_service import StorageService

router = APIRouter(prefix="/document", tags=["document"])


@router.post("/export")
def export_document(
    payload: ExportRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    project = (
        db.query(Project)
        .filter(Project.id == payload.project_id, Project.owner_id == user.id)
        .first()
    )
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    sections = (
        db.query(Section)
        .filter(Section.project_id == project.id)
        .order_by(Section.id)
        .all()
    )
    if not sections:
        raise HTTPException(status_code=400, detail="No sections to export")

    service = DocumentService()
    section_pairs = [(s.title, s.content) for s in sections]
    docx_data = service.generate_docx(project, section_pairs)

    if payload.format.lower() == "pdf":
        data = service.convert_docx_to_pdf(docx_data)
        file_name = f"{project.project_name}.pdf"
        fmt = "pdf"
    else:
        data = docx_data
        file_name = f"{project.project_name}.docx"
        fmt = "docx"

    object_key = StorageService().upload_bytes(file_name, data)
    doc = Document(project_id=project.id, format=fmt, object_key=object_key)
    db.add(doc)
    project.status = "exported"
    db.commit()
    return {"document_id": doc.id, "format": fmt, "object_key": object_key}
