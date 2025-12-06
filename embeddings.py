from langchain_community.embeddings import SentenceTransformerEmbeddings
from config import EMBEDDING_MODEL_NAME

def get_embedding_function():
    # Downloads the model defined in config.py (all-MiniLM-L6-v2)
    embeddings = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    return embeddings