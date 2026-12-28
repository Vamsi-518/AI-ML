class DecisionMakingAgent:
    def __init__(self):
        self.options = {
            "walk": 5,
            "bus": 8,
            "train": 9,
            "car": 7
        }
    def choose_action(self):
        return max(self.options, key=self.options.get)
    def get_score(self, action):
        return self.options.get(action, 0)
# Test cases
if __name__ == "__main__":
    agent = DecisionMakingAgent()
    assert agent.choose_action() == "train"
    assert agent.get_score("train") == 9
    assert agent.get_score("walk") == 5
    assert agent.get_score("unknown") == 0
    print("Best decision:", agent.choose_action())
    print("Score:", agent.get_score("train"))
    print("All test cases passed!")