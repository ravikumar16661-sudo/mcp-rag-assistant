import re

import requests
from bs4 import BeautifulSoup


def load_webpage(url):
    """
    Download a webpage and return its title and cleaned text.
    """

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(
            f"Failed to load webpage. Status Code: {response.status_code}"
        )

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted elements
    for tag in soup([
        "script",
        "style",
        "nav",
        "header",
        "footer",
        "aside",
        "noscript",
    ]):
        tag.decompose()

    # Extract page title
    title = soup.title.get_text(strip=True) if soup.title else "Untitled"

    # Extract visible text
    text = soup.get_text(separator="\n", strip=True)

    # Clean excessive blank lines
    text = re.sub(r"\n{2,}", "\n\n", text)

    return title, text