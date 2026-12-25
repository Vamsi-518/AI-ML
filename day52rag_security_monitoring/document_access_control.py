class DocumentAccessControl:
    def __init__(self):
        self.documents = {
            "doc1": {
                "content": "Python programming guide",
                "allowed_roles": ["admin", "student"]
            },
            "doc2": {
                "content": "Confidential company report",
                "allowed_roles": ["admin"]
            },
            "doc3": {
                "content": "Machine learning notes",
                "allowed_roles": ["admin", "student", "teacher"]
            }
        }
    def access_document(self, document_id, user_role):
        document = self.documents.get(document_id)
        if document is None:
            return {
                "allowed": False,
                "message": "Document not found"
            }
        if user_role not in document["allowed_roles"]:
            return {
                "allowed": False,
                "message": "Access denied"
            }
        return {
            "allowed": True,
            "message": "Access granted",
            "content": document["content"]
        }
if __name__ == "__main__":
    access = DocumentAccessControl()
    tests = [
        ("doc1", "student"),
        ("doc2", "student"),
        ("doc2", "admin"),
        ("doc99", "admin")
    ]
    for document_id, role in tests:
        result = access.access_document(document_id, role)
        print(document_id, role, result)
    # Test cases
    assert access.access_document("doc1", "student")["allowed"]
    assert not access.access_document("doc2", "student")["allowed"]
    assert access.access_document("doc2", "admin")["allowed"]
    assert not access.access_document("doc99", "admin")["allowed"]
    print("\nAll test cases passed!")
