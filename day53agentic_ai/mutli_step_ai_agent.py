class MultiStepAgent:
    def __init__(self):
        self.history = []
    def execute_step(self, step):
        actions = {
            "collect_data": "Data collected",
            "process_data": "Data processed",
            "analyze_data": "Data analyzed",
            "generate_report": "Report generated"
        }
        if step not in actions:
            raise ValueError("Unknown workflow step")
        result = actions[step]
        self.history.append(result)
        return result
    def run_workflow(self, steps):
        results = []
        for step in steps:
            results.append(self.execute_step(step))
        return results
# Test cases
if __name__ == "__main__":
    agent = MultiStepAgent()
    workflow = [
        "collect_data",
        "process_data",
        "analyze_data",
        "generate_report"
    ]
    results = agent.run_workflow(workflow)
    assert len(results) == 4
    assert results[0] == "Data collected"
    assert results[-1] == "Report generated"
    assert len(agent.history) == 4
    for result in results:
        print(result)
    print("All test cases passed!")