import os
import dspy
from app.config import settings


def configure_dspy():
    lm = dspy.LM(
        model=f"openai/{settings.LLM_MODEL}",
        api_key=settings.OPENAI_API_KEY,
        temperature=settings.TEMPERATURE,
        max_tokens=settings.MAX_TOKENS
    )
    dspy.configure(lm=lm)