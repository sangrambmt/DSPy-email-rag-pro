import json
from dspy_rag.pipeline import ask_dspy
from dspy_rag.evaluator import faithfulness

DATASET = "eval/golden_questions.jsonl"


def run():
    total = 0
    correct = 0
    faith_scores = []

    print("\nRunning DSPy Evaluation\n")

    with open(DATASET, "r") as f:
        for line in f:
            item = json.loads(line)

            q = item["question"]
            expected = item["expected"]

            result = ask_dspy(q)
            answer = result["answer"]

            is_correct = expected.lower() in answer.lower()
            score = faithfulness(answer, " ".join(result["sources"]))

            total += 1
            correct += int(is_correct)
            faith_scores.append(score)

            print("\n---")
            print("Q:", q)
            print("Expected:", expected)
            print("Answer:", answer)
            print("Correct:", is_correct)
            print("Faithfulness:", round(score, 3))

    print("\n=== Summary ===")
    print("Accuracy:", round(correct / total, 2))
    print("Avg Faithfulness:", round(sum(faith_scores) / total, 2))


if __name__ == "__main__":
    run()