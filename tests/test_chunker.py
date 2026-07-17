from app.ingestion.web_loader import load_webpage
from app.ingestion.chunker import create_chunks

url = "https://modelcontextprotocol.io/introduction"

text = load_webpage(url)

chunks = create_chunks(text)

print("Total Chunks:", len(chunks))

print("\nFirst Chunk:\n")
print(chunks[0])

print("\nSecond Chunk:\n")
print(chunks[1])