class ResearchAgent:
    def research(self, topic):
        return f"Research completed on {topic}"
class AnalysisAgent:
    def analyze(self, research):
        return f"Analysis of: {research}"
class ReportAgent:
    def generate(self, analysis):
        return f"Final Report: {analysis}"
class WorkflowAutomation:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.analysis_agent = AnalysisAgent()
        self.report_agent = ReportAgent()
    def execute(self, topic):
        research = self.research_agent.research(topic)
        analysis = self.analysis_agent.analyze(research)
        report = self.report_agent.generate(analysis)
        return report
# Test cases
workflow = WorkflowAutomation()
result = workflow.execute("Artificial Intelligence")
assert "Research completed" in result
assert "Analysis of" in result
assert "Final Report" in result
print(result)
print("All test cases passed!")