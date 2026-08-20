import chromadb
from chromadb.config import Settings

client = chromadb.PersistentClient(path="data/chroma", settings=Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection("financial_docs")
