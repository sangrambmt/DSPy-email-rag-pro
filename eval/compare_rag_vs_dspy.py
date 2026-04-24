import json
from dspy_rag.pipeline import ask_dspy
from app.retrieve import retrieve
from app.prompt import build_prompt
from app.llm import generate_answer

DATASET = "eval/golden_questions.jsonl"


def normal_rag(question):
    chunks = retrieve(question)
    prompt = build_prompt(question, chunks)
    return generate_answer(prompt)


def run():
    print("\nComparing DSPy vs Normal RAG\n")

    with open(DATASET, "r") as f:
        for line in f:
            item = json.loads(line)
            q = item["question"]

            dspy_ans = ask_dspy(q)["answer"]
            rag_ans = normal_rag(q)

            print("\n---")
            print("Q:", q)
            print("DSPy:", dspy_ans)
            print("RAG :", rag_ans)


if __name__ == "__main__":
    run()