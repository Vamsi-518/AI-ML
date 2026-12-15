conversation_memory = []
def chatbot(user_message):
    conversation_memory.append({
        "role": "user",
        "message": user_message
    })
    response = "I received your message: " + user_message
    conversation_memory.append({
        "role": "assistant",
        "message": response
    })
    return response
while True:
    message = input("\nYou: ")
    if message.lower() == "exit":
        break
    response = chatbot(message)
    print("Bot:", response)
print("\nConversation Memory:")
for item in conversation_memory:
    print(item["role"], ":", item["message"])