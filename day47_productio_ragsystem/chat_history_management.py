import json
import os
FILE_NAME = "chat_history.json"
def load_history():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []
def save_history(history):
    with open(FILE_NAME, "w") as file:
        json.dump(history, file, indent=4)
history = load_history()
while True:
    print("\n1. Add Message")
    print("2. View History")
    print("3. Clear History")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        message = input("Enter message: ")
        history.append({
            "message": message
        })
        save_history(history)
    elif choice == "2":
        for item in history:
            print(item["message"])
    elif choice == "3":
        history = []
        save_history(history)
        print("History cleared.")
    elif choice == "4":
        break
    else:
        print("Invalid choice.")