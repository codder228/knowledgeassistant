from dotenv import load_dotenv
from openai import AsyncOpenAI
from app.llm.provider import LLMProvider
import logging
import os


class OpenRouter(LLMProvider):
    def __init__(self, api_key, model):
        self.client = AsyncOpenAI(
            api_key=api_key, base_url="https://openrouter.ai/api/v1"
        )
        self.model = model

    async def generate(
        self,
        messages: list[dict],
    ) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )
        return response.choices[0].message.content


def create_llm_provider(provider, model, api_key) -> LLMProvider:
    if provider == "openai":
        return OpenRouter(model=model, provider=provider, api_key=api_key)
    else:  # TODO: Сделать другие модели ч-з добавление новых роутеров
        logging.log(msg="Тут ничего нет.")
        pass
