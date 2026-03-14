import json

from app.services.llm_gateway import LLMGateway


class OutlineService:
    def __init__(self) -> None:
        self.llm = LLMGateway()

    def generate_outline(
        self,
        project_name: str,
        parsed_result: str,
        provider: str | None = None,
        model: str | None = None,
    ) -> list[dict]:
        system_prompt = "你是一名资深投标总编，请输出投标书目录JSON数组。"
        user_prompt = f"""
项目名称：{project_name}
招标解析：{parsed_result}

输出格式：
[{{"title":"一、项目理解","description":""}}, ...]

要求：
1. 覆盖技术、实施、质量、团队、服务、商务响应。
2. 结构完整且可用于直接章节生成。
"""
        raw = self.llm.generate(
            system_prompt, user_prompt, provider=provider, model=model
        )
        try:
            start = raw.find("[")
            end = raw.rfind("]")
            items = json.loads(raw[start : end + 1])
            return [
                {"title": i["title"], "description": i.get("description", "")}
                for i in items
            ]
        except Exception:
            return [
                {"title": "一、项目理解", "description": "项目背景与目标理解"},
                {"title": "二、技术方案", "description": "总体技术路线与关键技术"},
                {"title": "三、实施方案", "description": "里程碑与资源计划"},
                {"title": "四、质量管理", "description": "质量保证与验收机制"},
                {"title": "五、团队介绍", "description": "组织架构与人员履历"},
                {"title": "六、服务方案", "description": "运维与售后服务承诺"},
                {"title": "七、商务响应", "description": "商务条款响应与报价说明"},
            ]
