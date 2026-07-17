from app.config import WEB_URL

from app.ingestion.crawler import get_links
from app.ingestion.web_loader import load_webpage
from app.ingestion.chunker import create_chunks

from app.embedding.embedder import create_embeddings
from app.embedding.vectordb import (
    clear_collection,
    store_in_chromadb,
)


def build_knowledge_base():
    """
    Crawl the documentation website, create embeddings,
    and store everything in ChromaDB.
    """

    print("\nStarting knowledge base creation...\n")

    # Step 1: Find all documentation pages
    print("Finding documentation pages...")
    urls = get_links(WEB_URL)

    print(f"Found {len(urls)} pages.\n")

    # Step 2: Clear the existing database
    clear_collection()

    total_chunks = 0

    # Step 3: Process every page
    for index, url in enumerate(urls, start=1):

        print(f"\n[{index}/{len(urls)}] Processing:")
        print(url)

        try:
            # Load webpage
            title, text = load_webpage(url)

            # Skip empty pages
            if not text.strip():
                print("Skipped (empty page)")
                continue

            # Chunk the text
            raw_chunks = create_chunks(text)

            chunks = [
            f"""Title: {title}

            Source: {url}

            Content:
            {chunk}"""
            for chunk in raw_chunks
   ]

            # Create embeddings
            embeddings = create_embeddings(chunks)

            # Store in ChromaDB
            store_in_chromadb(chunks,embeddings,url)

            total_chunks += len(chunks)

            print(f"Stored {len(chunks)} chunks.")

        except Exception as e:
            print(f"Error processing page: {e}")

    print("\n===================================")
    print("Knowledge Base Created Successfully!")
    print("===================================")
    print(f"Pages processed : {len(urls)}")
    print(f"Total chunks    : {total_chunks}")


if __name__ == "__main__":
    build_knowledge_base()