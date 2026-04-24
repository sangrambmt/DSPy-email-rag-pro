from dspy_rag.pipeline import ask_dspy

tests = [
    "What is the annual pricing?",
    "What is the go-live date?",
    "What issue was escalated?"
]

print("Testing DSPy pipeline...\n")

for q in tests:
    result = ask_dspy(q)

    print("\n---")
    print("Q:", q)
    print("A:", result["answer"])
    print("Sources:", result["sources"])

print("\nDSPy pipeline test complete!")