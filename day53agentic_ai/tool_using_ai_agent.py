class ToolUsingAgent:
    def calculator(self, a, b):
        return a + b
    def greet(self, name):
        return f"Hello, {name}!"
    def use_tool(self, tool_name, *args):
        if tool_name == "calculator":
            if len(args) != 2:
                raise ValueError("Calculator requires two numbers")
            return self.calculator(*args)
        elif tool_name == "greet":
            if len(args) != 1:
                raise ValueError("Greeting requires one name")
            return self.greet(*args)
        else:
            raise ValueError("Unknown tool")
# Test cases
if __name__ == "__main__":
    agent = ToolUsingAgent()
    assert agent.use_tool("calculator", 10, 20) == 30
    assert agent.use_tool("greet", "Krishna") == "Hello, Krishna!"
    try:
        agent.use_tool("unknown")
    except ValueError:
        print("Unknown tool handled successfully.")
    print("Calculator:", agent.use_tool("calculator", 10, 20))
    print("All test cases passed!")