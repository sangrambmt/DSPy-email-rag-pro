from openai import OpenAI
from app.config import settings
import time

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_answer(prompt: str) -> str:
    start_time = time.time()

    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=settings.TEMPERATURE,
        top_p=settings.TOP_P,
        max_tokens=settings.MAX_TOKENS
    )

    answer = response.choices[0].message.content.strip()

    # Logging (basic observability)
    if settings.LOGGING_ENABLED:
        latency = round((time.time() - start_time) * 1000, 2)
        usage = getattr(response, "usage", None)

        log_data = {
            "latency_ms": latency,
            "tokens_prompt": getattr(usage, "prompt_tokens", None) if usage else None,
            "tokens_completion": getattr(usage, "completion_tokens", None) if usage else None,
        }

        print(log_data)

    return answer