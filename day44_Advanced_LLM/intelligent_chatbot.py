
import re
import random
from collections import defaultdict
class IntelligentChatbot:
    def __init__(self):
        self.intents = defaultdict(list)
        self.history = []
    def add_intent(self, intent, patterns, responses):
        self.intents[intent] = {
            "patterns": patterns,
            "responses": responses
        }
    def identify_intent(self, message):
        message = set(re.findall(r"\w+", message.lower()))
        best_intent = None
        best_score = 0
        for intent, data in self.intents.items():
            for pattern in data["patterns"]:
                words = set(pattern.lower().split())
                score = len(message & words)
                if score > best_score:
                    best_score = score
                    best_intent = intent
        return best_intent
    def respond(self, message):
        intent = self.identify_intent(message)
        if intent is None:
            response = "Sorry, I could not understand."
        else:
            response = random.choice(
                self.intents[intent]["responses"]
            )
        self.history.append({
            "user": message,
            "bot": response
        })
        return response
    def show_history(self):
        for item in self.history:
            print("User:", item["user"])
            print("Bot:", item["bot"])
bot = IntelligentChatbot()
bot.add_intent(
    "greeting",
    ["hello", "hi", "good morning"],
    ["Hello! Welcome.", "Hi! How can I help?"]
)
bot.add_intent(
    "python",
    ["python programming", "learn python", "python language"],
    ["Python is a popular programming language."]
)
bot.add_intent(
    "ai",
    ["artificial intelligence", "learn ai", "what is ai"],
    ["AI enables machines to perform intelligent tasks."]
)
print("Intelligent Chatbot")
print("Type exit to stop")
while True:
    message = input("You: ")
    if message.lower() == "exit":
        break
    print("Bot:", bot.respond(message))
print("\nConversation History:")
bot.show_history()
