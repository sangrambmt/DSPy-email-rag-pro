from dspy_rag.config import configure_dspy
from dspy_rag.modules import RAGModule
from dspy_rag.retriever_adapter import get_context

configure_dspy()
rag = RAGModule()


def ask_dspy(question: str, top_k: int = 5):
    context, sources = get_context(question, top_k)

    if not context.strip():
        return {
            "answer": "I don't know based on the documents.",
            "sources": []
        }

    result = rag(question=question, context=context)

    return {
        "answer": result.answer,
        "sources": sources
    }