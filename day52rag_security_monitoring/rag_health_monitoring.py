
from datetime import datetime
class RAGHealthMonitor:
    def __init__(self):
        self.components = {
            "document_loader": True,
            "vectorizer": True,
            "retriever": True,
            "response_processor": True
        }
    def update_status(self, component, status):
        if component not in self.components:
            raise ValueError("Unknown component")
        if not isinstance(status, bool):
            raise ValueError("Status must be True or False")
        self.components[component] = status
    def check_health(self):
        failed = [
            name for name, status in self.components.items()
            if not status
        ]
        return {
            "status": "HEALTHY" if not failed else "DEGRADED",
            "failed_components": failed,
            "checked_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }
if __name__ == "__main__":
    monitor = RAGHealthMonitor()
    print("Initial health:")
    print(monitor.check_health())
    monitor.update_status("retriever", False)
    print("\nAfter retriever failure:")
    print(monitor.check_health())
    # Test cases
    assert monitor.check_health()["status"] == "DEGRADED"
    monitor.update_status("retriever", True)
    assert monitor.check_health()["status"] == "HEALTHY"
    try:
        monitor.update_status("unknown", False)
        assert False
    except ValueError:
        pass
    print("\nAll test cases passed!")
