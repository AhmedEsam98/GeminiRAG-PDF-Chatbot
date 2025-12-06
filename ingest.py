from config import SOURCE_DIRECTORY
from data_loader import load_documents
from chunking import split_documents
from embeddings import get_embedding_function
from vector_store import create_vector_db

def main():
    # 1. Load
    documents = load_documents(SOURCE_DIRECTORY)
    if not documents:
        print("No documents found. Exiting.")
        return

    # 2. Split
    texts = split_documents(documents)

    # 3. Embed
    embedding_function = get_embedding_function()

    # 4. Store
    create_vector_db(texts, embedding_function)

if __name__ == "__main__":
    main()