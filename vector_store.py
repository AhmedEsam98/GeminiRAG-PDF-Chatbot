from langchain_community.vectorstores import Chroma
from config import PERSIST_DIRECTORY

def create_vector_db(texts, embeddings):
    print(f"Creating vector database in {PERSIST_DIRECTORY}...")
    
    # Create the vector store
    db = Chroma.from_documents(
        documents=texts, 
        embedding=embeddings, 
        persist_directory=PERSIST_DIRECTORY
    )
    
    # In newer Chroma versions, persisting is automatic, but we call it just in case
    # db.persist() # (Optional in newer versions, but harmless)
    db = None
    print("Database created successfully.")