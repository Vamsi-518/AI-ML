class ReflectionAgent:

    def evaluate(self, answer):
        if not isinstance(answer, str) or not answer.strip():
            return {
                "status": "Failed",
                "feedback": "Answer is empty"
            }

        if len(answer.split()) < 5:
            return {
                "status": "Needs improvement",
                "feedback": "Provide more detailed information"
            }

        return {
            "status": "Good",
            "feedback": "Answer contains sufficient detail"
        }

    def improve(self, answer):
        evaluation = self.evaluate(answer)

        if evaluation["status"] != "Good":
            return answer.strip() + " Additional details should be provided."

        return answer


# Test cases
if __name__ == "__main__":
    agent = ReflectionAgent()

    short_answer = "AI is useful"

    result = agent.evaluate(short_answer)

    assert result["status"] == "Needs improvement"

    improved = agent.improve(short_answer)

    assert "Additional details" in improved

    good_answer = "Artificial intelligence helps solve complex real world problems."

    assert agent.evaluate(good_answer)["status"] == "Good"

    print("Evaluation:", result)
    print("Improved answer:", improved)

    print("All test cases passed!")