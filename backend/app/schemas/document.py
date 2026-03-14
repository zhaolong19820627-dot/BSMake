from pydantic import BaseModel


class ExportRequest(BaseModel):
    project_id: int
    format: str = "docx"
