class DataAgent:
    def process(self, data):
        return [value * 2 for value in data]
class AnalysisAgent:
    def analyze(self, data):
        return sum(data) / len(data) if data else 0
class ReportAgent:
    def generate(self, average):
        return f"Average value: {average}"
class CollaborationSystem:
    def __init__(self):
        self.data_agent = DataAgent()
        self.analysis_agent = AnalysisAgent()
        self.report_agent = ReportAgent()
    def execute(self, data):
        processed = self.data_agent.process(data)
        average = self.analysis_agent.analyze(processed)
        report = self.report_agent.generate(average)
        return report
# Test cases
if __name__ == "__main__":
    system = CollaborationSystem()
    result = system.execute([10, 20, 30])
    assert result == "Average value: 40.0"
    print(result)
    print("All test cases passed!")