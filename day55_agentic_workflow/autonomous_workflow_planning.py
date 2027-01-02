class WorkflowPlanner:
    def __init__(self):
        self.completed_tasks = []
    def create_plan(self, goal):
        plans = {
            "build chatbot": [
                "Collect requirements",
                "Prepare dataset",
                "Develop chatbot",
                "Test chatbot"
            ],
            "build website": [
                "Design website",
                "Develop frontend",
                "Develop backend",
                "Test website"
            ]
        }
        return plans.get(goal.lower(), [])
    def execute_plan(self, tasks):
        for task in tasks:
            print("Executing:", task)
            self.completed_tasks.append(task)
        return self.completed_tasks
# Test cases
planner = WorkflowPlanner()
tasks = planner.create_plan("build chatbot")
assert len(tasks) == 4
assert tasks[0] == "Collect requirements"
completed = planner.execute_plan(tasks)
assert len(completed) == 4
assert "Test chatbot" in completed
print("Completed tasks:", len(completed))
print("All test cases passed!")