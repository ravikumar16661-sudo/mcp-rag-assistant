import ollama

from app.config import OLLAMA_MODEL
from app.retrieval.retriever import search_documents


def ask_rag(question):
    """
    Ask the RAG system a question using retrieved documentation.
    """

    # ----------------------------------------
    # Retrieve documents
    # ----------------------------------------

    results = search_documents(question)

    # Keep only reasonably relevant documents
    results = [
        r for r in results
        if r["rerank_score"] > 3.0
    ]

    # No relevant documents
    if not results:
        return (
            "I could not find that information in the provided documents.",
            []
        )

    # ----------------------------------------
    # Build context
    # ----------------------------------------

    context_parts = []
    sources = []

    for result in results:

        context_parts.append(
            f"""
========================
SOURCE:
{result["source"]}

CONTENT:
{result["document"]}
========================
"""
        )

        if result["source"] not in sources:
            sources.append(result["source"])

    context = "\n\n".join(context_parts)

    # ----------------------------------------
    # Prompt
    # ----------------------------------------

    prompt = f"""
You are an expert assistant for the Model Context Protocol (MCP).

Your task is to answer ONLY using the supplied documents.

Rules:

- Use only the supplied documents.
- Never use outside knowledge.
- Never guess or make assumptions.
- If the answer cannot be found in the documents, reply exactly:

I could not find that information in the provided documents.

- Combine information from multiple documents when appropriate.
- Prefer official definitions over examples.
- Ignore navigation menus, page headers, page footers, and duplicated content.
- Begin immediately with the answer.
- Do NOT write "Here is the answer".
- Do NOT write "Explanation".
- Do NOT mention the documents or context.
- Use plain English.
- Answer in one paragraph.
- Maximum 5 sentences.

DOCUMENTS

{context}

QUESTION

{question}

ANSWER
"""

    # ----------------------------------------
    # Generate answer
    # ----------------------------------------

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.1,
            "top_p": 0.9,
            "num_predict": 512
        }
    )

    return response["message"]["content"], sources