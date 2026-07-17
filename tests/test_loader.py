from web_loader import load_webpage

url = "https://modelcontextprotocol.io/introduction"

text = load_webpage(url)

print(text[:1000])