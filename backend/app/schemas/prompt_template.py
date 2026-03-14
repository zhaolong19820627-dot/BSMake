from pydantic import BaseModel


class PromptTemplateIn(BaseModel):
    name: str
    section_type: str
    system_prompt: str
    user_prompt: str
    enabled: bool = True


class PromptTemplateOut(PromptTemplateIn):
    id: int

    class Config:
        from_attributes = True
