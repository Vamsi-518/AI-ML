import re
from collections import deque
class ContextAwareChatbot:
    def __init__(self, memory_limit=10):
        self.memory = deque(maxlen=memory_limit)
        self.knowledge = {
            "python": "Python is a popular programming language.",
            "machine learning": "Machine learning enables computers to learn from data.",
            "deep learning": "Deep learning uses artificial neural networks.",
            "llm": "LLM stands for Large Language Model.",
            "artificial intelligence": "AI enables machines to perform intelligent tasks."
        }
    def preprocess(self, text):
        return re.findall(r"\b\w+\b", text.lower())
    def identify_topic(self, message):
        message = message.lower()
        for topic in self.knowledge:
            if topic in message:
                return topic
        return None
    def get_previous_context(self):
        if not self.memory:
            return None
        return self.memory[-1]["topic"]
    def generate_response(self, message):
        topic = self.identify_topic(message)
        if topic is None:
            topic = self.get_previous_context()
        if topic and topic in self.knowledge:
            response = self.knowledge[topic]
        else:
            response = "Please tell me more about your question."
        self.memory.append({
            "message": message,
            "topic": topic,
            "response": response
        })
        return response
    def show_memory(self):
        print("\nConversation Memory:")
        for item in self.memory:
            print("User:", item["message"])
            print("Topic:", item["topic"])
            print("Bot:", item["response"])
    def run(self):
        print("Context Aware Chatbot")
        print("Type exit to stop.")
        while True:
            message = input("\nYou: ").strip()
            if message.lower() == "exit":
                print("Bot: Goodbye!")
                break
            response = self.generate_response(message)
            print("Bot:", response)
bot = ContextAwareChatbot()
bot.run()
bot.show_memory()
