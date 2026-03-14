from sqlalchemy.orm import Session

from app.models.prompt_template import PromptTemplate
from app.prompts.default_templates import DEFAULT_PROMPTS


class PromptTemplateService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def ensure_defaults(self) -> None:
        if self.db.query(PromptTemplate).count() > 0:
            return
        for item in DEFAULT_PROMPTS:
            self.db.add(PromptTemplate(**item))
        self.db.commit()

    def get_template(self, section_type: str) -> PromptTemplate | None:
        return (
            self.db.query(PromptTemplate)
            .filter(
                PromptTemplate.section_type == section_type,
                PromptTemplate.enabled.is_(True),
            )
            .first()
        )
