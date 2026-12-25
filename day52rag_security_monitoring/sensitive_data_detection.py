
import re
class SensitiveDataDetector:
    def __init__(self):
        self.patterns = {
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            "phone": r"(?<!\d)(?:\+91[- ]?)?[6-9]\d{9}(?!\d)",
            "pan": r"\b[A-Z]{5}\d{4}[A-Z]\b"
        }
    # Detect sensitive information
    def detect(self, text):
        findings = {}
        for name, pattern in self.patterns.items():
            matches = re.findall(pattern, text)
            findings[name] = matches
        findings["contains_sensitive_data"] = any(
            findings[name] for name in self.patterns
        )
        return findings
    # Mask sensitive information
    def mask(self, text):
        for name, pattern in self.patterns.items():
            if name == "email":
                replacement = "[EMAIL_REDACTED]"
            elif name == "phone":
                replacement = "[PHONE_REDACTED]"
            elif name == "pan":
                replacement = "[PAN_REDACTED]"
            text = re.sub(pattern, replacement, text)
        return text
# Main program
if __name__ == "__main__":
    detector = SensitiveDataDetector()
    # Enter your own details here
    sample = (
        "Name: Vamsi Krishna. "
        "Email: chmnvkrishna@gmail.com. "
        "Phone: 9502158357. "
        "PAN: CWHPV9359G"
    )
    # Detection
    print("========== SENSITIVE DATA DETECTION ==========")
    result = detector.detect(sample)
    for key, value in result.items():
        print(f"{key}: {value}")
    # Masking
    print("\n========== MASKED DATA ==========")
    masked_text = detector.mask(sample)
    print(masked_text)
    # Test cases
    print("\n========== TEST CASES ==========")
    test_text = (
        "Email: test@gmail.com "
        "Phone: 9876543210 "
        "PAN: ABCDE1234F"
    )
    test_result = detector.detect(test_text)
    assert test_result["contains_sensitive_data"] is True
    assert len(test_result["email"]) == 1
    assert len(test_result["phone"]) == 1
    assert len(test_result["pan"]) == 1
    masked = detector.mask(test_text)
    assert "[EMAIL_REDACTED]" in masked
    assert "[PHONE_REDACTED]" in masked
    assert "[PAN_REDACTED]" in masked
    # Test empty input
    empty_result = detector.detect("Hello World")
    assert empty_result["contains_sensitive_data"] is False
    print("Test Case 1: Email detection - PASSED")
    print("Test Case 2: Phone detection - PASSED")
    print("Test Case 3: PAN detection - PASSED")
    print("Test Case 4: Email masking - PASSED")
    print("Test Case 5: Phone masking - PASSED")
    print("Test Case 6: PAN masking - PASSED")
    print("Test Case 7: Empty input - PASSED")
    print("\nAll test cases passed successfully!")
