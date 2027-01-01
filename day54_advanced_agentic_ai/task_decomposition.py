class TaskDecompositionAgent:
    def __init__(self):
        self.task_templates = {
            "build chatbot": [
                "Collect requirements",
                "Prepare conversation data",
                "Develop chatbot logic",
                "Test chatbot",
                "Deploy chatbot"
            ],
            "build website": [
                "Collect requirements",
                "Design website",
                "Develop frontend",
                "Develop backend",
                "Test website",
                "Deploy website"
            ]
        }
    def decompose(self, task):
        task = task.lower().strip()
        return self.task_templates.get(
            task,
            ["Analyze task", "Create execution plan"]
        )
# Test cases
if __name__ == "__main__":
    agent = TaskDecompositionAgent()
    result = agent.decompose("build chatbot")
    assert len(result) == 5
    assert result[0] == "Collect requirements"
    assert result[-1] == "Deploy chatbot"
    print("Subtasks:")
    for index, task in enumerate(result, start=1):
        print(f"{index}. {task}")
    print("All test cases passed!")