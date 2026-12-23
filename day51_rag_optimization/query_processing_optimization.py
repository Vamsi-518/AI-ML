import re
def optimize_query(query):
    query = query.lower().strip()
    query = re.sub(r"[^a-z0-9\s]", " ", query)
    words = query.split()
    stop_words = {"the", "is", "a", "an", "please", "tell", "me"}
    optimized = []
    for word in words:
        if word not in stop_words and word not in optimized:
            optimized.append(word)
    return " ".join(optimized)
if __name__ == "__main__":
    test_queries = [
        "Please tell me about Python!",
        "What is the Machine Learning?",
        "Python Python RAG RAG system"
    ]
    for query in test_queries:
        print("Original:", query)
        print("Optimized:", optimize_query(query))
        print()
    # Test cases
    assert optimize_query("Python Python RAG") == "python rag"
    assert optimize_query("Please tell me Python!") == "python"
    assert optimize_query("Machine Learning") == "machine learning"
    print("All test cases passed!")
