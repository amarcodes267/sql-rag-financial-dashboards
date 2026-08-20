import google.generativeai as genai
from utils.config import GEMINI_API_KEY


def get_embeddings():
    def embed_fn(texts):
        result = genai.embed_content(
            model="models/embedding-001",
            content=texts[0] if isinstance(texts, list) else texts,
            task_type="retrieval_query",
        )
        return result["embedding"]
    return embed_fn
