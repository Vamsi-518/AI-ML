class WeatherTool:
    def get_weather(self, city):
        weather_data = {
            "Hyderabad": "krish",
            "Delhi": "Cloudy",
            "Mumbai": "Rainy"
        }
        return weather_data.get(city, "Weather unavailable")
class TextTool:
    def count_words(self, text):
        return len(text.split())
    def uppercase(self, text):
        return text.upper()
class CustomToolAgent:
    def __init__(self):
        self.weather = WeatherTool()
        self.text = TextTool()
    def run_tool(self, tool, value):
        if tool == "weather":
            return self.weather.get_weather(value)
        elif tool == "word_count":
            return self.text.count_words(value)
        elif tool == "uppercase":
            return self.text.uppercase(value)
        return "Invalid tool"
# Test cases
agent = CustomToolAgent()
assert agent.run_tool("weather", "Hyderabad") == "krish"
assert agent.run_tool("word_count", "Python is very useful") == 4
assert agent.run_tool("uppercase", "python") == "PYTHON"
assert agent.run_tool("weather", "Unknown") == "Weather unavailable"
print("Weather:", agent.run_tool("weather", "Hyderabad"))
print("Word count:", agent.run_tool("word_count", "Python is very useful"))
print("Uppercase:", agent.run_tool("uppercase", "python"))
print("All test cases passed!")