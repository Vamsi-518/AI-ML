class ReactiveAgent:
    def react(self, sensor_input):
        actions = {
            "obstacle": "Stop and change direction",
            "clear": "Move forward",
            "danger": "Activate emergency stop",
            "low_battery": "Recharge battery"
        }
        return actions.get(sensor_input, "Wait and observe")
# Test cases
if __name__ == "__main__":
    agent = ReactiveAgent()
    assert agent.react("obstacle") == "Stop and change direction"
    assert agent.react("clear") == "Move forward"
    assert agent.react("danger") == "Activate emergency stop"
    assert agent.react("low_battery") == "Recharge battery"
    print(agent.react("obstacle"))
    print("All test cases passed!")