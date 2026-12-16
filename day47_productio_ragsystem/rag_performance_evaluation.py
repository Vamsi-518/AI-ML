def evaluate_rag(retrieved, relevant):
    retrieved_set = set(retrieved)
    relevant_set = set(relevant)
    true_positive = len(retrieved_set & relevant_set)
    precision = (
        true_positive / len(retrieved_set)
        if retrieved_set else 0
    )
    recall = (
        true_positive / len(relevant_set)
        if relevant_set else 0
    )
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )
    return precision, recall, f1
retrieved = ["doc1", "doc2", "doc4"]
relevant = ["doc1", "doc2", "doc3"]
precision, recall, f1 = evaluate_rag(
    retrieved, relevant
)
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))