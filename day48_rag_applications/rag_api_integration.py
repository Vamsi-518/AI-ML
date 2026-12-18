from flask import Flask, request, jsonify
import chromadb
app = Flask(__name__)
client = chromadb.PersistentClient(
    path="./api_database"
)
collection = client.get_or_create_collection(
    name="api_documents"
)
@app.route("/add", methods=["POST"])
def add_document():
    data = request.get_json()
    if not data or not data.get("id") or not data.get("text"):
        return jsonify({"error": "ID and text are required"}), 400
    collection.upsert(
        ids=[data["id"]],
        documents=[data["text"]]
    )
    return jsonify({"message": "Document added"})
@app.route("/search", methods=["GET"])
def search():
    query = request.args.get("query", "").strip()
    if not query:
        return jsonify({"error": "Query is required"}), 400
    results = collection.query(
        query_texts=[query],
        n_results=3
    )
    return jsonify({
        "results": results["documents"][0]
    })
if __name__ == "__main__":
    app.run(debug=True)