import requests
from bs4 import BeautifulSoup


def get_links(url):
    """
    Return documentation links from a page.
    """

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    links = set()

    for link in soup.find_all("a", href=True):
        href = link["href"]

        if href.startswith("/"):
            href = "https://modelcontextprotocol.io" + href

        if href.startswith("https://modelcontextprotocol.io"):
            links.add(href)

    return sorted(links)


if __name__ == "__main__":
    urls = get_links("https://modelcontextprotocol.io/introduction")

    print(f"Found {len(urls)} links\n")

    for url in urls:
        print(url)