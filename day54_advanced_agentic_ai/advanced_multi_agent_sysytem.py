class ResearchAgent:
    def research(self, topic):
        return {
            "topic": topic,
            "information": [
                f"Introduction to {topic}",
                f"Applications of {topic}",
                f"Benefits of {topic}"
            ]
        }
class AnalysisAgent:
    def analyze(self, research_data):
        information = research_data["information"]
        return {
            "topic": research_data["topic"],
            "points": len(information),
            "summary": ", ".join(information)
        }
class WritingAgent:
    def write(self, analysis):
        return (
            f"Report on {analysis['topic']}\n"
            f"Total information points: {analysis['points']}\n"
            f"Summary: {analysis['summary']}"
        )
class ReviewAgent:
    def review(self, report):
        if len(report.strip()) < 20:
            return False
        return True
class AdvancedMultiAgentSystem:
    def __init__(self):
        self.researcher = ResearchAgent()
        self.analyzer = AnalysisAgent()
        self.writer = WritingAgent()
        self.reviewer = ReviewAgent()
    def run(self, topic):
        research = self.researcher.research(topic)
        analysis = self.analyzer.analyze(research)
        report = self.writer.write(analysis)
        approved = self.reviewer.review(report)
        return {
            "research": research,
            "analysis": analysis,
            "report": report,
            "approved": approved
        }
# Test cases
if __name__ == "__main__":
    system = AdvancedMultiAgentSystem()
    result = system.run("Artificial Intelligence")
    assert result["research"]["topic"] == "Artificial Intelligence"
    assert result["analysis"]["points"] == 3
    assert result["approved"] is True
    assert "Report on Artificial Intelligence" in result["report"]
    print("FINAL MULTI-AGENT REPORT")
    print("-----------------------")
    print(result["report"])
    print("\nReview status:", result["approved"])
    print("\nAll test cases passed!")