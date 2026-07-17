import uuid
import chromadb

from app.config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
)

# Create (or open) the database
client = chromadb.PersistentClient(path=CHROMA_DB_PATH)


def get_collection():
    """
    Return the ChromaDB collection.
    """
    return client.get_or_create_collection(
        name=COLLECTION_NAME
    )


def clear_collection():
    """
    Delete and recreate the collection.
    """

    try:
        client.delete_collection(COLLECTION_NAME)
        print("Existing collection deleted.")
    except Exception:
        print("No existing collection found.")

    get_collection()

    print("New collection created.")


def store_in_chromadb(chunks, embeddings, source_url):
    """
    Store chunks, embeddings and metadata in ChromaDB.
    """

    collection = get_collection()

    ids = [str(uuid.uuid4()) for _ in chunks]

    metadatas = [
        {"source": source_url}
        for _ in chunks
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=[embedding.tolist() for embedding in embeddings],
        metadatas=metadatas,
    )
