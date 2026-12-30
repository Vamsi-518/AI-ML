class AgentEvaluator:

    def __init__(self):
        self.results = {}

    def evaluate(self, agent_name, completed, total):
        if total <= 0:
            raise ValueError("Total tasks must be greater than zero")

        if not 0 <= completed <= total:
            raise ValueError("Invalid completed task count")

        score = (completed / total) * 100

        self.results[agent_name] = score

        return score

    def best_agent(self):
        if not self.results:
            return None

        return max(self.results, key=self.results.get)

    def show_results(self):
        return self.results.copy()


# Test cases
if __name__ == "__main__":
    evaluator = AgentEvaluator()

    evaluator.evaluate("Research Agent", 8, 10)
    evaluator.evaluate("Writing Agent", 9, 10)
    evaluator.evaluate("Analysis Agent", 7, 10)

    assert evaluator.results["Research Agent"] == 80
    assert evaluator.results["Writing Agent"] == 90
    assert evaluator.best_agent() == "Writing Agent"

    print("Agent performance:")

    for name, score in evaluator.show_results().items():
        print(f"{name}: {score:.1f}%")

    print("Best agent:", evaluator.best_agent())

    print("All test cases passed!")