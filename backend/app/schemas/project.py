from datetime import date

from pydantic import BaseModel


class ProjectCreate(BaseModel):
    project_name: str
    tender_company: str
    project_type: str
    budget: float | None = None
    deadline: date | None = None


class ProjectOut(ProjectCreate):
    id: int
    status: str
    archived: bool

    class Config:
        from_attributes = True
