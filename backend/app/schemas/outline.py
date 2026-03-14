from pydantic import BaseModel


class OutlineGenerateRequest(BaseModel):
    project_id: int
    provider: str | None = None
    model: str | None = None


class OutlineItemIn(BaseModel):
    title: str
    order_no: int
    description: str | None = None


class OutlineReorderRequest(BaseModel):
    project_id: int
    items: list[OutlineItemIn]
