from openai import AsyncOpenAI

from app.core.config import get_settings

settings = get_settings()


class DeepSeekClient:
    def __init__(self) -> None:
        self.client = AsyncOpenAI(
            api_key=settings.deepseek_api_key,
            base_url=settings.deepseek_base_url,
        )
        self.model = settings.deepseek_model

    async def chat(self, question: str) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "你是一个企业内部知识库问答助手。"
                        "当前还没有接入知识库检索，所以你只能基于通用知识回答。"
                        "回答要清晰、简洁、可靠。"
                    ),
                },
                {
                    "role": "user",
                    "content": question,
                },
            ],
            temperature=0.2,
        )

        content = response.choices[0].message.content

        if content is None:
            return ""

        return content


deepseek_client = DeepSeekClient()
