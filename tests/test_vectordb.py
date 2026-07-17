from app.ingestion.web_loader import load_webpage
from app.ingestion.chunker import create_chunks
from app.embedding.embedder import create_embeddings
from app.embedding.vectordb import store_in_chromadb

url = "https://modelcontextprotocol.io/introduction"

text = load_webpage(url)

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

store_in_chromadb(chunks, embeddings)