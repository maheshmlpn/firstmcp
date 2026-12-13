from main import greet


def test_greet_returns_message():
    result = greet("Alice")
    assert result == "Hello, Alice! How can I help you today?. I am a tool that can assist you with various tasks. Please let me know what you need help with."
