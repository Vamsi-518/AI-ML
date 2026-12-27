class AIAgent:
    def observe(self, environment):
        return environment
    def decide(self, observation):
        if observation == "hot":
            return "Turn on fan"
        elif observation == "cold":
            return "Turn on heater"
        else:
            return "Maintain current temperature"
    def act(self, decision):
        return f"Agent action: {decision}"
    def run(self, environment):
        observation = self.observe(environment)
        decision = self.decide(observation)
        return self.act(decision)
# Test cases
if __name__ == "__main__":
    agent = AIAgent()
    assert agent.run("hot") == "Agent action: Turn on fan"
    assert agent.run("cold") == "Agent action: Turn on heater"
    assert agent.run("normal") == (
        "Agent action: Maintain current temperature"
    )
    print(agent.run("hot"))
    print("All test cases passed!")