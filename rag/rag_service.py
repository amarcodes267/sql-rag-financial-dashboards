import math
from google import genai
from google.genai import types

from utils.config import GEMINI_API_KEY


client = genai.Client(api_key=GEMINI_API_KEY)

EMBEDDING_MODEL = "gemini-embedding-001"

INDEXED_DOCUMENTS = []


# ---------------------------------------------------------
# SPLIT PDF TEXT INTO SMALL CHUNKS
# ---------------------------------------------------------

def chunk_text(text, chunk_size=1200, overlap=200):
    text = text.replace("\r", "\n")

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# ---------------------------------------------------------
# CREATE EMBEDDING
# ---------------------------------------------------------

def create_embedding(text):

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            output_dimensionality=256
        )
    )

    return response.embeddings[0].values


# ---------------------------------------------------------
# INDEX DOCUMENT
# ---------------------------------------------------------

def index_documents(documents):

    global INDEXED_DOCUMENTS

    INDEXED_DOCUMENTS = []

    for document in documents:

        chunks = chunk_text(document)

        for chunk in chunks:

            embedding = create_embedding(chunk)

            INDEXED_DOCUMENTS.append({
                "text": chunk,
                "embedding": embedding
            })

    return INDEXED_DOCUMENTS


# ---------------------------------------------------------
# COSINE SIMILARITY
# ---------------------------------------------------------

def cosine_similarity(a, b):

    dot = sum(
        x * y
        for x, y in zip(a, b)
    )

    norm_a = math.sqrt(
        sum(x * x for x in a)
    )

    norm_b = math.sqrt(
        sum(x * x for x in b)
    )

    if norm_a == 0 or norm_b == 0:
        return 0

    return dot / (norm_a * norm_b)


# ---------------------------------------------------------
# SEARCH
# ---------------------------------------------------------

def search(query, top_k=3):

    if not INDEXED_DOCUMENTS:
        return []

    query_embedding = create_embedding(query)

    results = []

    for document in INDEXED_DOCUMENTS:

        score = cosine_similarity(
            query_embedding,
            document["embedding"]
        )

        results.append({
            "text": document["text"],
            "score": score
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:top_k]