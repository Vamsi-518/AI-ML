class Agent:
    def __init__(self, name):
        self.name = name
        self.inbox = []
    def send_message(self, receiver, message):
        receiver.receive_message(self.name, message)
    def receive_message(self, sender, message):
        self.inbox.append({
            "sender": sender,
            "message": message
        })
    def read_messages(self):
        return self.inbox
# Test cases
if __name__ == "__main__":
    agent1 = Agent("Research Agent")
    agent2 = Agent("Writing Agent")
    agent1.send_message(
        agent2,
        "Research data is ready."
    )
    messages = agent2.read_messages()
    assert len(messages) == 1
    assert messages[0]["sender"] == "Research Agent"
    assert messages[0]["message"] == "Research data is ready."
    print("Received messages:")
    for message in messages:
        print(message)
    print("All test cases passed!")