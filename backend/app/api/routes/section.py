from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.outline import OutlineItem
from app.models.project import Project
from app.models.section import Section
from app.models.user import User
from app.schemas.section import (
    SectionBatchGenerateRequest,
    SectionGenerateRequest,
    SectionUpdateRequest,
)
from app.services.section_service import SectionService

router = APIRouter(prefix="/section", tags=["section"])


@router.post("/generate")
def generate_section(
    payload: SectionGenerateRequest,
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

    section = SectionService(db).generate_section(
        project=project,
        title=payload.title,
        section_type=payload.section_type,
        provider=payload.provider,
        model=payload.model,
    )
    project.status = "writing"
    db.commit()
    return {"id": section.id, "title": section.title, "content": section.content}


@router.post("/generate_all")
def generate_all_sections(
    payload: SectionBatchGenerateRequest,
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

    outline_items = (
        db.query(OutlineItem)
        .filter(OutlineItem.project_id == project.id)
        .order_by(OutlineItem.order_no)
        .all()
    )
    service = SectionService(db)
    generated = []
    for item in outline_items:
        section = service.generate_section(
            project=project,
            title=item.title,
            section_type="general",
            provider=payload.provider,
            model=payload.model,
        )
        generated.append({"id": section.id, "title": section.title})
    project.status = "generated"
    db.commit()
    return {"generated": generated}


@router.get("/{project_id}")
def list_sections(
    project_id: int,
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
    sections = (
        db.query(Section)
        .filter(Section.project_id == project_id)
        .order_by(Section.id)
        .all()
    )
    return [
        {"id": s.id, "title": s.title, "content": s.content, "version": s.version}
        for s in sections
    ]


@router.put("/{section_id}")
def update_section(
    section_id: int,
    payload: SectionUpdateRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    section = (
        db.query(Section)
        .join(Project, Project.id == Section.project_id)
        .filter(Section.id == section_id, Project.owner_id == user.id)
        .first()
    )
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    section.content = payload.content
    section.version += 1
    db.commit()
    return {"ok": True, "version": section.version}
