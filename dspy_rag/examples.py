from dspy_rag.pipeline import ask_dspy

if __name__ == "__main__":
    while True:
        q = input(">> ")
        if q in ["exit", "quit"]:
            break

        result = ask_dspy(q)

        print("\nAnswer:")
        print(result["answer"])

        print("\nSources:")
        print(result["sources"])