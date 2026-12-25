class InputValidator:
    def __init__(self, max_length=200):
        self.max_length = max_length
    def validate(self, query):
        if not isinstance(query, str):
            return False, "Query must be text"
        query = query.strip()
        if not query:
            return False, "Query cannot be empty"
        if len(query) > self.max_length:
            return False, "Query exceeds maximum length"
        if not any(char.isalnum() for char in query):
            return False, "Query must contain letters or numbers"
        return True, "Valid query"
if __name__ == "__main__":
    validator = InputValidator(max_length=50)
    test_queries = [
        "What is Retrieval Augmented Generation?",
        "",
        "!!!",
        "A" * 60
    ]
    for query in test_queries:
        valid, message = validator.validate(query)
        print("Query:", repr(query))
        print("Valid:", valid)
        print("Message:", message)
        print()
    # Test cases
    assert validator.validate("What is Python?")[0] is True
    assert validator.validate("")[0] is False
    assert validator.validate("!!!")[0] is False
    assert validator.validate("A" * 60)[0] is False
    assert validator.validate(123)[0] is False
    print("All test cases passed!")
