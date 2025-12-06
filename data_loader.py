import os
import sys

try:
    import pwd
except ImportError:
    import unittest.mock
    sys.modules['pwd'] = unittest.mock.Mock()
# ---------------------------------

from langchain_community.document_loaders.pdf import PDFMinerLoader

def load_documents(source_dir):
    documents = []
    print(f"Scanning {source_dir} for PDF files...")
    
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.endswith(".pdf"):
                file_path = os.path.join(root, file)
                print(f"Loading: {file}")
                try:
                    loader = PDFMinerLoader(file_path)
                    documents.extend(loader.load())
                except Exception as e:
                    print(f"Error loading {file}: {e}")
    
    return documents