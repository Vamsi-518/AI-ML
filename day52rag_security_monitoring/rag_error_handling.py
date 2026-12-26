
class RAGError(Exception):
    pass
class DocumentNotFoundError(RAGError):
    pass
class InvalidQueryError(RAGError):
    pass
class RAGErrorHandler:
    def __init__(self, documents):
        self.documents = documents
    def retrieve(self, query):
        try:
            if not isinstance(query, str) or not query.strip():
                raise InvalidQueryError("Invalid query")
            results = [
                document for document in self.documents
                if query.lower() in document.lower()
            ]
            if not results:
                raise DocumentNotFoundError(
                    "No matching document found"
                )
            return {
                "success": True,
                "results": results,
                "error": None
            }
        except InvalidQueryError as error:
            return {
                "success": False,
                "results": [],
                "error": str(error)
            }
        except DocumentNotFoundError as error:
            return {
                "success": False,
                "results": [],
                "error": str(error)
            }
if __name__ == "__main__":
    documents = [
        "Python programming language",
        "Machine learning algorithms",
        "RAG document retrieval"
    ]
    handler = RAGErrorHandler(documents)
    queries = ["Python", "", "Java"]
    for query in queries:
        print("\nQuery:", repr(query))
        print(handler.retrieve(query))
    # Test cases
    assert handler.retrieve("Python")["success"] is True
    assert handler.retrieve("")["success"] is False
    assert handler.retrieve("Java")["success"] is False
    print("\nAll test cases passed!")
