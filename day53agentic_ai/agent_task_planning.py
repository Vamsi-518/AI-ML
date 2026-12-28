class TaskPlanningAgent:
    def __init__(self):
        self.tasks = []
    def add_task(self, task, priority):
        if not isinstance(priority, int) or isinstance(priority, bool):
            raise ValueError("Priority must be an integer")
        if priority < 1:
            raise ValueError("Priority must be at least 1")
        self.tasks.append({
            "task": task,
            "priority": priority
        })
    def create_plan(self):
        return sorted(
            self.tasks,
            key=lambda item: item["priority"]
        )
    def execute_plan(self):
        return [
            f"Executing: {item['task']}"
            for item in self.create_plan()
        ]
# Test cases
if __name__ == "__main__":
    agent = TaskPlanningAgent()
    agent.add_task("Complete assignment", 2)
    agent.add_task("Attend interview", 1)
    agent.add_task("Read Python", 3)
    plan = agent.create_plan()
    assert plan[0]["task"] == "Attend interview"
    assert plan[1]["task"] == "Complete assignment"
    assert plan[2]["task"] == "Read Python"
    print("Task execution:")
    for task in agent.execute_plan():
        print(task)
    print("All test cases passed!")