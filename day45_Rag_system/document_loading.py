with open("sample.txt", "w") as file:
    file.write("Python is a programming language.")
with open("sample.txt", "r") as file:
    content = file.read()
print("Document Content:")
print(content)