def faithfulness(answer: str, context: str) -> float:
    a = set(answer.lower().split())
    c = set(context.lower().split())

    if not a:
        return 0.0

    return len(a & c) / len(a)