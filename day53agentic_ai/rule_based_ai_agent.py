class RuleBasedAgent:
    def __init__(self):
        self.rules = {
            "hello": "Hello! How can I help you?",
            "bye": "Goodbye!",
            "help": "I am your AI assistant.",
            "thanks": "You're welcome!"
        }
    def respond(self, message):
        message = message.lower().strip()
        return self.rules.get(
            message,
            "Sorry, I don't understand."
        )
# Test cases
if __name__ == "__main__":
    agent = RuleBasedAgent()
    assert agent.respond("hello") == "Hello! How can I help you?"
    assert agent.respond("bye") == "Goodbye!"
    assert agent.respond("help") == "I am your AI assistant."
    assert agent.respond("unknown") == "Sorry, I don't understand."
    print(agent.respond("hello"))
    print("All test cases passed!")