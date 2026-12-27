class GoalBasedAgent:
    def __init__(self, goal):
        self.goal = goal
    def create_plan(self, current_state):
        if current_state == self.goal:
            return ["Goal already achieved"]
        plans = {
            "reach_office": [
                "Leave home",
                "Find transport",
                "Travel to office",
                "Reach office"
            ],
            "learn_python": [
                "Open Python editor",
                "Study Python concepts",
                "Practice programs",
                "Complete exercises"
            ]
        }
        return plans.get(self.goal, ["No plan available"])
    def run(self, current_state):
        return self.create_plan(current_state)
# Test cases
if __name__ == "__main__":
    agent = GoalBasedAgent("learn_python")
    result = agent.run("beginning")
    assert len(result) == 4
    assert result[-1] == "Complete exercises"
    print("Goal plan:")
    for step in result:
        print("-", step)
    print("All test cases passed!")