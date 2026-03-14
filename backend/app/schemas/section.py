from pydantic import BaseModel


class SectionGenerateRequest(BaseModel):
    project_id: int
    title: str
    section_type: str = "general"
    provider: str | None = None
    model: str | None = None


class SectionUpdateRequest(BaseModel):
    content: str


class SectionBatchGenerateRequest(BaseModel):
    project_id: int
    provider: str | None = None
    model: str | None = None
