class ResearchAgent:
    def execute(self, task):
        return f"Research completed for: {task}"
class WritingAgent:
    def execute(self, research):
        return f"Writing completed using: {research}"
class ReviewAgent:
    def execute(self, document):
        return f"Review completed: {document}"
class MultiAgentSystem:
    def __init__(self):
        self.researcher = ResearchAgent()
        self.writer = WritingAgent()
        self.reviewer = ReviewAgent()
    def run(self, task):
        research = self.researcher.execute(task)
        document = self.writer.execute(research)
        review = self.reviewer.execute(document)
        return {
            "research": research,
            "writing": document,
            "review": review
        }
# Test cases
if __name__ == "__main__":
    system = MultiAgentSystem()
    result = system.run("Artificial Intelligence")
    assert "Research completed" in result["research"]
    assert "Writing completed" in result["writing"]
    assert "Review completed" in result["review"]
    for key, value in result.items():
        print(key, ":", value)
    print("All test cases passed!")