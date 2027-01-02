class DynamicToolAgent:
    def __init__(self):
        self.tools = {
            "calculator": self.calculate,
            "greeting": self.greet,
            "text": self.process_text
        }
    def calculate(self, request):
        a, b = request
        return a + b
    def greet(self, request):
        return f"Hello, {request}!"
    def process_text(self, request):
        return request.upper()
    def select_tool(self, task):
        task = task.lower()
        if "add" in task:
            return "calculator"
        elif "hello" in task or "greet" in task:
            return "greeting"
        elif "uppercase" in task:
            return "text"
        return None
    def execute(self, task, data):
        selected_tool = self.select_tool(task)
        if selected_tool is None:
            return "No suitable tool found"
        return self.tools[selected_tool](data)
# Test cases
agent = DynamicToolAgent()
assert agent.execute("add numbers", (10, 15)) == 25
assert agent.execute("greet user", "Krishna") == "Hello, Krishna!"
assert agent.execute("uppercase text", "python") == "PYTHON"
assert agent.execute("unknown task", None) == "No suitable tool found"
print("Calculation:", agent.execute("add numbers", (10, 15)))
print("Greeting:", agent.execute("greet user", "Krishna"))
print("Text:", agent.execute("uppercase text", "python"))
print("All test cases passed!")