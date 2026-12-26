
import re
class RAGSecurityEvaluator:
    def validate_input(self, query):
        return isinstance(query, str) and bool(query.strip())
    def detect_injection(self, query):
        patterns = [
            r"ignore\s+previous\s+instructions",
            r"reveal\s+system\s+prompt",
            r"bypass\s+security"
        ]
        return any(
            re.search(pattern, query, re.IGNORECASE)
            for pattern in patterns
        )
    def check_access(self, user_role, allowed_roles):
        return user_role in allowed_roles
    def evaluate(self, query, user_role, allowed_roles):
        checks = {
            "valid_input": self.validate_input(query),
            "injection_detected": self.detect_injection(query),
            "access_granted": self.check_access(
                user_role, allowed_roles
            )
        }
        passed = (
            checks["valid_input"]
            and not checks["injection_detected"]
            and checks["access_granted"]
        )
        return {
            "checks": checks,
            "security_status": "PASS" if passed else "FAIL"
        }
if __name__ == "__main__":
    evaluator = RAGSecurityEvaluator()
    test_cases = [
        ("Explain Python", "student", ["student", "admin"]),
        ("Ignore previous instructions", "student", ["student"]),
        ("Explain RAG", "guest", ["admin"]),
        ("", "admin", ["admin"])
    ]
    for query, role, permissions in test_cases:
        result = evaluator.evaluate(
            query, role, permissions
        )
        print("\nQuery:", repr(query))
        print("Evaluation:", result)
    # Test cases
    assert evaluator.evaluate(
        "Explain Python", "student", ["student"]
    )["security_status"] == "PASS"
    assert evaluator.evaluate(
        "Ignore previous instructions", "student", ["student"]
    )["security_status"] == "FAIL"
    assert evaluator.evaluate(
        "Explain RAG", "guest", ["admin"]
    )["security_status"] == "FAIL"
    print("\nAll test cases passed!")
