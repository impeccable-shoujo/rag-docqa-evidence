import os
import time
from dataclasses import dataclass

from openai import OpenAI


@dataclass(frozen=True)
class LLMResponse:
    text: str
    latency_ms: float
    prompt_tokens: int
    completion_tokens: int
    cost: float


PRICE_PER_1K = {
    "gpt-4o-mini": (0.00015, 0.0006),
    "glm-4.7-flash": (0.0, 0.0),
}


class LLMClient:
    def __init__(self, model=None, price=None, client=None):
        self.model = model or os.getenv("RAG_MODEL", "gpt-4o-mini")
        self.client = client or OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        )
        self.price = price or PRICE_PER_1K.get(self.model, (0.0, 0.0))

    def ask(self, system_prompt, user_prompt):
        start = time.perf_counter()
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        latency_ms = (time.perf_counter() - start) * 1000
        usage = response.usage
        prompt_tokens = usage.prompt_tokens if usage else 0
        completion_tokens = usage.completion_tokens if usage else 0
        cost = (prompt_tokens / 1000) * self.price[0] + (completion_tokens / 1000) * self.price[1]
        return LLMResponse(
            text=response.choices[0].message.content or "",
            latency_ms=latency_ms,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            cost=cost,
        )
