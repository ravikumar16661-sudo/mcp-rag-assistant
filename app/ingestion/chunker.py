from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(text, chunk_size=700, chunk_overlap=150):
    """
    Split text into overlapping chunks using LangChain's
    RecursiveCharacterTextSplitter.

    This splitter tries to preserve paragraphs and sentences
    before splitting into smaller chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",   # Paragraph
            "\n",     # Line
            ". ",     # Sentence
            " ",      # Word
            ""        # Character
        ]
    )

    chunks = splitter.split_text(text)

    return chunks