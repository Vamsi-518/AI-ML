class AgentMemory:
    def __init__(self):
        self.memory = {}
    def remember(self, key, value):
        self.memory[key] = value
    def recall(self, key):
        return self.memory.get(key, "Information not found")
    def forget(self, key):
        return self.memory.pop(key, None)
    def show_memory(self):
        return self.memory.copy()
# Test cases
if __name__ == "__main__":
    agent = AgentMemory()
    agent.remember("name", "Krishna")
    agent.remember("skill", "Python")
    assert agent.recall("name") == "Krishna"
    assert agent.recall("skill") == "Python"
    assert agent.recall("city") == "Information not found"
    agent.forget("skill")
    assert agent.recall("skill") == "Information not found"
    print("Agent memory:", agent.show_memory())
    print("All test cases passed!")