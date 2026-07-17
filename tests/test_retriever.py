from app.retrieval.retriever import search_documents

question = "How do I connect to an MCP server?"

documents = search_documents(question)

print("\nRetrieved Documents:\n")

for i, doc in enumerate(documents, start=1):
    print(f"\nResult {i}\n")
    print(doc)