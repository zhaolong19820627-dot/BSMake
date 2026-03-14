from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.outline import OutlineItem
from app.models.project import Project
from app.models.section import Section
from app.models.user import User
from app.services.risk_service import RiskService

router = APIRouter(prefix="/risk", tags=["risk"])


@router.get("/analyze/{project_id}")
def analyze_risk(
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

    outline_titles = [
        item.title
        for item in db.query(OutlineItem)
        .filter(OutlineItem.project_id == project.id)
        .order_by(OutlineItem.order_no)
    ]
    section_contents = [
        s.content for s in db.query(Section).filter(Section.project_id == project.id)
    ]

    report = RiskService().detect_risk(
        project.parsed_result or "", outline_titles, section_contents
    )
    return report
