class IntelligentAIAgent:
    def __init__(self):
        self.memory = []
        self.completed_tasks = []
    def observe(self, task):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("Task must be a non-empty string")
        return task.strip().lower()
    def decide(self, task):
        if "calculate" in task:
            return "calculator"
        elif "greet" in task:
            return "greeting"
        elif "learn" in task:
            return "learning"
        return "general"
    def act(self, decision):
        actions = {
            "calculator": "Calculator task identified",
            "greeting": "Greeting task identified",
            "learning": "Learning task identified",
            "general": "General task identified"
        }
        return actions[decision]
    def run(self, task):
        observation = self.observe(task)
        decision = self.decide(observation)
        self.memory.append({
            "task": observation,
            "decision": decision
        })
        result = self.act(decision)
        self.completed_tasks.append(observation)
        return result
# Test cases
if __name__ == "__main__":
    agent = IntelligentAIAgent()
    test_cases = [
        ("calculate two numbers", "Calculator task identified"),
        ("greet the user", "Greeting task identified"),
        ("learn Python", "Learning task identified"),
        ("write a report", "General task identified")
    ]
    for task, expected in test_cases:
        result = agent.run(task)
        print("Task:", task)
        print("Result:", result)
        assert result == expected
    assert len(agent.memory) == 4
    assert len(agent.completed_tasks) == 4
    print("\nAgent memory:")
    for item in agent.memory:
        print(item)
    print("\nAll test cases passed!")