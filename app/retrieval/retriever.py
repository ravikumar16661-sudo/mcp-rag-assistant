import chromadb

from sentence_transformers import (
    SentenceTransformer,
    CrossEncoder,
)

from app.config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    RERANKER_MODEL,
)

# Open the existing ChromaDB database
client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

# Open the collection
collection = client.get_collection(COLLECTION_NAME)

# Embedding model (used for vector search)
embedding_model = SentenceTransformer(EMBEDDING_MODEL)

# CrossEncoder reranker
reranker = CrossEncoder(RERANKER_MODEL)


def search_documents(question, n_results=5):
    """
    Retrieve documents from ChromaDB and rerank them
    using a CrossEncoder.
    """

    # Convert question into an embedding
    query_embedding = embedding_model.encode(question).tolist()

    # Retrieve more candidates
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=30
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    # -------------------------------------------------
    # Remove duplicate pages
    # -------------------------------------------------

    unique_results = []
    seen_sources = set()

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):

        source = metadata["source"]

        if source in seen_sources:
            continue

        seen_sources.add(source)

        unique_results.append(
            {
                "document": document,
                "source": source,
                "distance": distance,
            }
        )

    # -------------------------------------------------
    # CrossEncoder reranking
    # -------------------------------------------------

    pairs = [
        (question, result["document"])
        for result in unique_results
    ]

    scores = reranker.predict(pairs)

    for result, score in zip(unique_results, scores):
        result["rerank_score"] = float(score)

    # Sort by rerank score
    unique_results.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    # -------------------------------------------------
    # Remove extremely weak matches
    # -------------------------------------------------

    filtered_results = [
        result
        for result in unique_results
        if result["rerank_score"] > 0
    ]

    # If too many were removed, fall back
    if len(filtered_results) < n_results:
        filtered_results = unique_results

    final_results = filtered_results[:n_results]

    # -------------------------------------------------
    # Debug Output
    # -------------------------------------------------

    DEBUG = False

    if DEBUG:
        print("\n========== FINAL RETRIEVED DOCUMENTS ==========\n")

        for result in final_results:

            print(f"Source        : {result['source']}")
            print(f"Vector Score  : {result['distance']:.4f}")
            print(f"Rerank Score  : {result['rerank_score']:.4f}")
            print("Preview:")
            print(result["document"][:300])
            print("-" * 80)

        print("==============================================\n")
    # Print only the top retrieved document
    #if final_results:
        #print("\n========== TOP RETRIEVED CHUNK ==========\n")
        #print(final_results[0]["document"])
        #print("\n=========================================\n")
    return final_results