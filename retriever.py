from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from config import PERSIST_DIRECTORY, EMBEDDING_MODEL_NAME
import os

def get_retriever(k=3, search_type="similarity"):
    """
    Create and return a retriever from the vector database.
    
    Args:
        k (int): Number of documents to retrieve (default: 3)
        search_type (str): Type of search - "similarity", "mmr", or "similarity_score_threshold"
    
    Returns:
        retriever: A LangChain retriever object
    """
    
    # Check if database exists
    if not os.path.exists(PERSIST_DIRECTORY):
        raise FileNotFoundError(f"Database not found at {PERSIST_DIRECTORY}. Please run ingest.py first.")
    
    # Initialize embeddings
    embedding_function = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    
    # Load vector database
    db = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=embedding_function)
    
    # Create retriever based on search type
    if search_type == "similarity":
        retriever = db.as_retriever(search_kwargs={"k": k})
    
    elif search_type == "mmr":
        # MMR (Maximal Marginal Relevance) - diverse results
        retriever = db.as_retriever(
            search_type="mmr",
            search_kwargs={"k": k, "fetch_k": k * 2}
        )
    
    elif search_type == "similarity_score_threshold":
        # Only return results above a certain similarity score
        retriever = db.as_retriever(
            search_type="similarity_score_threshold",
            search_kwargs={"score_threshold": 0.5, "k": k}
        )
    
    else:
        raise ValueError(f"Unknown search_type: {search_type}")
    
    return retriever


def search_documents(query, k=3):
    """
    Directly search the vector database without using a chain.
    
    Args:
        query (str): The search query
        k (int): Number of results to return
    
    Returns:
        list: List of Document objects
    """
    
    if not os.path.exists(PERSIST_DIRECTORY):
        raise FileNotFoundError(f"Database not found at {PERSIST_DIRECTORY}. Please run ingest.py first.")
    
    # Initialize embeddings
    embedding_function = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    
    # Load vector database
    db = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=embedding_function)
    
    # Perform similarity search
    results = db.similarity_search(query, k=k)
    
    return results


def search_with_scores(query, k=3):
    """
    Search documents and return them with similarity scores.
    
    Args:
        query (str): The search query
        k (int): Number of results to return
    
    Returns:
        list: List of tuples (Document, score)
    """
    
    if not os.path.exists(PERSIST_DIRECTORY):
        raise FileNotFoundError(f"Database not found at {PERSIST_DIRECTORY}. Please run ingest.py first.")
    
    # Initialize embeddings
    embedding_function = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    
    # Load vector database
    db = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=embedding_function)
    
    # Perform similarity search with scores
    results = db.similarity_search_with_score(query, k=k)
    
    return results