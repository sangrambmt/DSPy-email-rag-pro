from typing import List, Dict


def build_prompt(question: str, chunks: List[Dict]) -> str:
    """
    Builds a strict grounded prompt with citation enforcement.
    """

    if not chunks:
        return f"""
You are a strict assistant.

No context is available.

Question:
{question}

Answer:
I don't know based on the documents.
"""

    context_blocks = []

    for i, chunk in enumerate(chunks):
        text = chunk["text"]
        meta = chunk.get("meta", {})

        source = meta.get("file_name") or meta.get("file") or "Source unavailable"

        context_blocks.append(
            f"[Source: {source}]\n{text}"
        )

    context = "\n\n".join(context_blocks)

    prompt = f"""
You are a strict document-based assistant.

Rules:
- Answer ONLY using the provided context.
- Do NOT use outside knowledge.
- Do NOT infer or assume anything.
- If the answer is not explicitly in the context, say exactly:
  "I don't know based on the documents."
- Always include source citations in format [Source: file_name].
- If source is missing, write: [Source: Source unavailable].

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt.strip()