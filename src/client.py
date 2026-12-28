import random
import logging
import asyncio
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

class OpenAIClient:
    def __init__(self, api_key):
        self.client = AsyncOpenAI(
            api_key = api_key,
            timeout = 30,
            default_headers={"Accept-Encoding": "gzip, deflate"},
        )
    
    async def ask(self, instruction: str, full_question: str, *, model: str = "gpt-4o-mini", max_output_tokens: int = 1000) -> str:
        try:
            response = await self.client.responses.create(
                model = model,
                instructions = instruction,
                input = full_question,
                max_output_tokens = max_output_tokens,
            )
            return response.output_text.strip()
        except Exception as error:
            logger.error(f"Error: OpenAI API")
            logger.error(error)
            raise RuntimeError(
                "OpenAI API Error"
            ) from error

    async def close(self) -> None:
        await self.client.close()


class MockOpenAIClient():
    def __init__(self, api_key: str):
        pass

    async def ask(self, instruction: str, full_question: str) -> str:
        await asyncio.sleep(random.uniform(1, 5))

        return "This is a mocked AI response."

    async def close(self):
        pass