class AutonomousTaskAgent:

    def __init__(self):
        self.completed_tasks = []

    def execute_task(self, task):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("Task cannot be empty")

        result = f"Completed: {task}"
        self.completed_tasks.append(task)

        return result

    def execute_all(self, tasks):
        results = []

        for task in tasks:
            results.append(self.execute_task(task))

        return results


# Test cases
if __name__ == "__main__":
    agent = AutonomousTaskAgent()

    tasks = [
        "Collect data",
        "Process data",
        "Generate report"
    ]

    results = agent.execute_all(tasks)

    assert len(results) == 3
    assert len(agent.completed_tasks) == 3
    assert results[0] == "Completed: Collect data"

    for result in results:
        print(result)

    print("All test cases passed!")