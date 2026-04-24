import dspy
from dspy_rag.signatures import GroundedAnswer


class RAGModule(dspy.Module):
    def __init__(self):
        super().__init__()
        self.generate = dspy.ChainOfThought(GroundedAnswer)

    def forward(self, question, context):
        return self.generate(
            question=question,
            context=context
        )