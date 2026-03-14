from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.outline import OutlineItem
from app.models.project import Project
from app.models.user import User
from app.schemas.outline import OutlineGenerateRequest, OutlineReorderRequest
from app.services.outline_service import OutlineService

router = APIRouter(prefix="/outline", tags=["outline"])


@router.post("/generate")
def generate_outline(
    payload: OutlineGenerateRequest,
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

    db.query(OutlineItem).filter(OutlineItem.project_id == project.id).delete()
    items = OutlineService().generate_outline(
        project.project_name,
        project.parsed_result or "",
        provider=payload.provider,
        model=payload.model,
    )
    created = []
    for idx, item in enumerate(items, start=1):
        obj = OutlineItem(
            project_id=project.id,
            title=item["title"],
            description=item["description"],
            order_no=idx,
        )
        db.add(obj)
        created.append(obj)
    project.status = "outlined"
    db.commit()

    return {
        "items": [
            {"title": x.title, "order_no": x.order_no, "description": x.description}
            for x in created
        ]
    }


@router.get("/{project_id}")
def get_outline(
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
    items = (
        db.query(OutlineItem)
        .filter(OutlineItem.project_id == project_id)
        .order_by(OutlineItem.order_no)
        .all()
    )
    return [
        {
            "id": i.id,
            "title": i.title,
            "order_no": i.order_no,
            "description": i.description,
        }
        for i in items
    ]


@router.post("/reorder")
def reorder_outline(
    payload: OutlineReorderRequest,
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

    db.query(OutlineItem).filter(OutlineItem.project_id == project.id).delete()
    for item in payload.items:
        db.add(
            OutlineItem(
                project_id=project.id,
                title=item.title,
                order_no=item.order_no,
                description=item.description,
            )
        )
    db.commit()
    return {"ok": True}
