from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.section import Section
from app.services.llm_gateway import LLMGateway
from app.services.prompt_service import PromptTemplateService


class SectionService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.llm = LLMGateway()
        self.prompt_service = PromptTemplateService(db)

    def generate_section(
        self,
        project: Project,
        title: str,
        section_type: str,
        provider: str | None,
        model: str | None,
    ) -> Section:
        template = self.prompt_service.get_template(section_type)
        system_prompt = (
            template.system_prompt
            if template
            else "你是一名资深投标专家，请用正式投标语言生成章节内容。"
        )
        user_template = (
            template.user_prompt
            if template
            else "请根据项目信息和评分标准编写章节，覆盖关键评分点并保持条理清晰。"
        )

        user_prompt = f"""
项目名称：{project.project_name}
招标方：{project.tender_company}
项目类型：{project.project_type}
章节标题：{title}
招标解析：{project.parsed_result or "暂无"}

指令：{user_template}
"""

        content = self.llm.generate(
            system_prompt, user_prompt, provider=provider, model=model
        )
        section = Section(
            project_id=project.id,
            title=title,
            content=content,
            version=1,
            ai_provider=provider,
            ai_model=model,
        )
        self.db.add(section)
        self.db.commit()
        self.db.refresh(section)
        return section
