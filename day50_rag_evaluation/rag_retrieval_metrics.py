
def precision_recall_f1(relevant, retrieved):
    relevant_set = set(relevant)
    retrieved_set = set(retrieved)
    true_positive = len(
        relevant_set.intersection(retrieved_set)
    )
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
def mean_reciprocal_rank(relevant, retrieved):
    relevant_set = set(relevant)
    for rank, document in enumerate(retrieved, start=1):
        if document in relevant_set:
            return 1 / rank
    return 0
relevant_documents = [1, 2, 4]
retrieved_documents = [1, 3, 2, 5]
precision, recall, f1 = precision_recall_f1(
    relevant_documents,
    retrieved_documents
)
mrr = mean_reciprocal_rank(
    relevant_documents,
    retrieved_documents
)
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))
print("MRR:", round(mrr, 2))
# Test cases
assert round(precision, 2) == 0.50
assert round(recall, 2) == 0.67
assert round(f1, 2) == 0.57
assert round(mrr, 2) == 1.00
print("\nAll test cases passed.")
