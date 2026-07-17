from app.ingestion.web_loader import load_webpage
from app.ingestion.chunker import create_chunks
from app.embedding.embedder import create_embeddings

url = "https://modelcontextprotocol.io/introduction"

text = load_webpage(url)

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

print("Number of chunks:", len(chunks))

print("Number of embeddings:", len(embeddings))

print("Embedding dimensions:", len(embeddings[0]))

print("\nFirst 10 values of first embedding:\n")

print(embeddings[0][:10])