from app.retrieve import retrieve


def get_context(question: str, top_k: int = 5):
    chunks = retrieve(question, top_k)

    context = []
    sources = []

    for c in chunks:
        text = c["text"]
        meta = c.get("meta", {})
        source = meta.get("file_name") or meta.get("file") or "Source unavailable"

        context.append(f"[Source: {source}]\n{text}")
        sources.append(source)

    return "\n\n".join(context), list(set(sources))