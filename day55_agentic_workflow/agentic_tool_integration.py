class CalculatorTool:
    def add(self, a, b):
        return a + b
    def multiply(self, a, b):
        return a * b
class GreetingTool:
    def greet(self, name):
        return f"Hello, {name}!"
class ToolAgent:
    def __init__(self):
        self.calculator = CalculatorTool()
        self.greeting = GreetingTool()
    def execute(self, tool_name, *args):
        if tool_name == "add":
            return self.calculator.add(*args)
        elif tool_name == "multiply":
            return self.calculator.multiply(*args)
        elif tool_name == "greet":
            return self.greeting.greet(*args)
        return "Tool not found"
# Test cases
agent = ToolAgent()
assert agent.execute("add", 10, 20) == 30
assert agent.execute("multiply", 5, 4) == 20
assert agent.execute("greet", "Krishna") == "Hello, Krishna!"
assert agent.execute("unknown") == "Tool not found"
print("Add:", agent.execute("add", 10, 20))
print("Multiply:", agent.execute("multiply", 5, 4))
print("Greeting:", agent.execute("greet", "Krishna"))
print("All test cases passed!")