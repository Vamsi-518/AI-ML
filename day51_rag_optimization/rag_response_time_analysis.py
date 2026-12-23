import time
def process_response(question, context):
    start = time.perf_counter()
    if not question.strip():
        raise ValueError("Question cannot be empty")
    if not context.strip():
        response = "No relevant context found."
    else:
        response = f"Based on the retrieved context: {context}"
    elapsed = time.perf_counter() - start
    return response, elapsed
if __name__ == "__main__":
    test_data = [
        ("What is Python?", "Python is a programming language."),
        ("What is RAG?", "RAG retrieves relevant documents."),
        ("What is AI?", "AI enables intelligent systems.")
    ]
    total_time = 0
    for question, context in test_data:
        response, latency = process_response(question, context)
        print("\nQuestion:", question)
        print("Response:", response)
        print("Time:", round(latency, 6), "seconds")
        total_time += latency
    average = total_time / len(test_data)
    print("\nAverage response processing time:",
          round(average, 6), "seconds")
    # Test cases
    assert len(test_data) == 3
    assert average >= 0
    try:
        process_response("", "Some context")
        assert False
    except ValueError:
        pass
    print("All test cases passed!")
