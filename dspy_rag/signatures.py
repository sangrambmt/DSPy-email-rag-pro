import dspy


class GroundedAnswer(dspy.Signature):
    """
    Answer ONLY from context.
    If not found:
    I don't know based on the documents.
    """

    question = dspy.InputField()
    context = dspy.InputField()
    answer = dspy.OutputField()