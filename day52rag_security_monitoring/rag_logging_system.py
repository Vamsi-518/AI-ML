
import logging
class RAGLogger:
    def __init__(self, filename="rag_application.log"):
        self.logger = logging.getLogger("RAGApplication")
        self.logger.setLevel(logging.INFO)
        if not self.logger.handlers:
            handler = logging.FileHandler(
                filename, encoding="utf-8"
            )
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s"
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
    def log_query(self, query):
        self.logger.info("Query received")
    def log_success(self, message):
        self.logger.info(message)
    def log_error(self, message):
        self.logger.error(message)
if __name__ == "__main__":
    rag_logger = RAGLogger()
    rag_logger.log_query("Explain RAG")
    rag_logger.log_success("Document retrieval completed")
    rag_logger.log_error("Document retrieval failed")
    print("RAG logging completed.")
    print("Check rag_application.log")
    # Test cases
    assert rag_logger.logger.level == logging.INFO
    assert len(rag_logger.logger.handlers) > 0
    print("All test cases passed!")
