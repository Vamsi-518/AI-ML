class AgentOrchestrator:
    def __init__(self):
        self.execution_log = []
    def execute_agent(self, agent_name, task):
        result = f"{agent_name} completed: {task}"
        self.execution_log.append(result)
        return result
    def run_workflow(self, task):
        results = []
        agents = [
            "Research Agent",
            "Analysis Agent",
            "Writing Agent",
            "Review Agent"
        ]
        for agent in agents:
            result = self.execute_agent(agent, task)
            results.append(result)
        return results
# Test cases
if __name__ == "__main__":
    orchestrator = AgentOrchestrator()
    results = orchestrator.run_workflow("AI Research")
    assert len(results) == 4
    assert "Research Agent" in results[0]
    assert "Review Agent" in results[-1]
    for result in results:
        print(result)
    print("All test cases passed!")