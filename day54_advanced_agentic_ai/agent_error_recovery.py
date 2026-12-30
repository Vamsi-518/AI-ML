class ErrorRecoveryAgent:

    def execute(self, task, fail_first=False):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("Task cannot be empty")

        attempts = 0
        max_attempts = 3

        while attempts < max_attempts:
            attempts += 1

            try:
                if fail_first and attempts == 1:
                    raise RuntimeError("Temporary execution error")

                return {
                    "status": "success",
                    "attempts": attempts,
                    "result": f"Completed: {task}"
                }

            except RuntimeError as error:
                if attempts == max_attempts:
                    return {
                        "status": "failed",
                        "attempts": attempts,
                        "error": str(error)
                    }

        return {"status": "failed"}


# Test cases
if __name__ == "__main__":
    agent = ErrorRecoveryAgent()

    result1 = agent.execute("Process data")
    result2 = agent.execute("Generate report", fail_first=True)

    assert result1["status"] == "success"
    assert result1["attempts"] == 1

    assert result2["status"] == "success"
    assert result2["attempts"] == 2

    print("Normal execution:", result1)
    print("Recovery execution:", result2)

    print("All test cases passed!")