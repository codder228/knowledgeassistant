from app.llm import create_llm_provider
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()
key = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("LLM_MODEL")


async def main():
    llm = create_llm_provider(api_key=key, model=model, provider="openai")

    answer = await llm.generate(
        messages=[
            {
                "role": "user",
                "content": "Привет!На сколько вырос доллар за последние 50 лет?",
            }
        ]
    )
    print(answer)


if __name__ == "__main__":
    asyncio.run(main())
