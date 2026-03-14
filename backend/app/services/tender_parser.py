import json
from io import BytesIO

from docx import Document as DocxDocument
from pypdf import PdfReader

from app.services.llm_gateway import LLMGateway


class TenderParserService:
    def __init__(self) -> None:
        self.llm = LLMGateway()

    def extract_text(self, file_bytes: bytes, file_type: str) -> str:
        ext = file_type.lower()
        if ext == "pdf":
            reader = PdfReader(BytesIO(file_bytes))
            return "\n".join(page.extract_text() or "" for page in reader.pages)

        if ext in {"doc", "docx"}:
            doc = DocxDocument(BytesIO(file_bytes))
            return "\n".join(paragraph.text for paragraph in doc.paragraphs)

        return file_bytes.decode("utf-8", errors="ignore")

    def parse_tender(
        self, content: str, provider: str | None = None, model: str | None = None
    ) -> dict:
        system_prompt = "你是招标文件解析引擎，请提取核心信息并输出严格JSON。"
        user_prompt = f"""
请解析以下招标内容并返回JSON：

字段必须包含：
- project_name
- scoring_rules (数组)
- technical_requirements (数组)
- business_requirements (数组)
- project_background

内容：
{content[:12000]}
"""
        raw = self.llm.generate(
            system_prompt, user_prompt, provider=provider, model=model, temperature=0.1
        )
        try:
            start = raw.find("{")
            end = raw.rfind("}")
            return json.loads(raw[start : end + 1])
        except Exception:
            return {
                "project_name": "未识别项目",
                "project_background": "AI解析失败，返回基础结构。",
                "scoring_rules": ["请手动补充评分点"],
                "technical_requirements": ["请手动补充技术要求"],
                "business_requirements": ["请手动补充商务要求"],
            }
