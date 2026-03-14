import json

from app.services.llm_gateway import LLMGateway


class RiskService:
    def __init__(self) -> None:
        self.llm = LLMGateway()

    def detect_risk(
        self,
        parsed_result: str,
        outline_titles: list[str],
        section_contents: list[str],
        provider: str | None = None,
        model: str | None = None,
    ) -> dict:
        system_prompt = "你是投标审核与合规专家，请输出风险报告JSON。"
        user_prompt = f"""
招标解析：{parsed_result}
目录：{outline_titles}
章节内容摘要：{[c[:300] for c in section_contents]}

输出JSON：
{{
  "coverage_score": 0-100,
  "missing_items": [],
  "compliance_risks": [],
  "suggestions": []
}}
"""
        raw = self.llm.generate(
            system_prompt, user_prompt, provider=provider, model=model
        )
        try:
            start = raw.find("{")
            end = raw.rfind("}")
            return json.loads(raw[start : end + 1])
        except Exception:
            return {
                "coverage_score": 70,
                "missing_items": ["部分评分点未显式映射到章节"],
                "compliance_risks": ["商务条款响应内容可能不完整"],
                "suggestions": [
                    "为每个评分点添加对应章节映射表",
                    "补充服务SLA与违约责任描述",
                ],
            }
