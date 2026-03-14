from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

from app.core.config import get_settings


class LLMGateway:
    def __init__(self) -> None:
        self.settings = get_settings()

    def _build_client(self, provider: str, model: str, temperature: float):
        provider = (provider or self.settings.llm_default_provider).lower()

        if provider == "openai":
            return ChatOpenAI(
                model=model,
                temperature=temperature,
                api_key=self.settings.openai_api_key,
            )

        if provider == "claude":
            return ChatAnthropic(
                model=model,
                temperature=temperature,
                api_key=self.settings.anthropic_api_key,
            )

        if provider == "deepseek":
            return ChatOpenAI(
                model=model,
                temperature=temperature,
                api_key=self.settings.deepseek_api_key,
                base_url=self.settings.deepseek_base_url,
            )

        if provider == "ollama":
            return ChatOllama(
                model=model,
                temperature=temperature,
                base_url=self.settings.ollama_base_url,
            )

        raise ValueError(f"Unsupported provider: {provider}")

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        provider: str | None = None,
        model: str | None = None,
        temperature: float = 0.2,
    ) -> str:
        selected_provider = provider or self.settings.llm_default_provider
        selected_model = model or self.settings.llm_default_model

        if selected_provider in {"openai", "claude", "deepseek"} and not any(
            [
                self.settings.openai_api_key,
                self.settings.anthropic_api_key,
                self.settings.deepseek_api_key,
            ]
        ):
            return "[Mock AI Output] 未检测到云模型密钥，已返回本地演示文稿。"

        try:
            client = self._build_client(selected_provider, selected_model, temperature)
            response = client.invoke(
                [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=user_prompt),
                ]
            )
            return (
                response.content
                if isinstance(response.content, str)
                else str(response.content)
            )
        except Exception as exc:
            return f"[AI Generation Fallback] 生成失败，原因: {exc}"
