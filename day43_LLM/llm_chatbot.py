responses = {
    "hello": "Hello! How can I help you?",
    "python": "Python is a programming language.",
    "ai": "AI means Artificial Intelligence.",
    "ml": "ML means Machine Learning."
}
print("Simple AI Chatbot")
print("Type exit to stop")
while True:
    user = input("You: ").lower()
    if user == "exit":
        print("Bot: Goodbye!")
        break
    response = responses.get(
        user,
        "Sorry, I don't know that answer."
    )
    print("Bot:", response)