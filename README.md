# 📄 PDF Chat Application

A Streamlit-based application that allows you to chat with your PDF documents using Google Gemini AI and vector search capabilities.

## 🌟 Features

- **PDF Document Processing**: Upload and process multiple PDF files
- **Intelligent Search**: Uses vector embeddings for semantic search
- **AI-Powered Responses**: Leverages Google Gemini 2.5 Flash for natural language answers
- **Source Citations**: View the exact document sections used to generate answers
- **Customizable Retrieval**: Adjust the number of chunks and search methods
- **Chat Interface**: Clean, intuitive Streamlit-based UI with chat history

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **LangChain**: Framework for LLM applications
- **Google Gemini API**: Large language model for responses
- **ChromaDB**: Vector database for document storage
- **Sentence Transformers**: Text embeddings (all-MiniLM-L6-v2)
- **PDFMiner**: PDF text extraction

## 📋 Prerequisites

- Python 3.10 or higher
- Google Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))
- Conda or pip for package management

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd "Search Your PDF App"
```

### 2. Create Virtual Environment

**Using Conda:**
```bash
conda create -n envo python=3.10
conda activate envo
```

**Using venv:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your-gemini-api-key-here
```

## 📁 Project Structure

```
Search Your PDF App/
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration settings
├── retriever.py                    # Retriever logic and search functions
├── ingest.py                       # Document ingestion pipeline
├── data_loader.py                  # PDF loading functionality
├── chunking.py                     # Text splitting logic
├── embeddings.py                   # Embedding generation
├── vector_store.py                 # Vector database creation
├── test_gemini.py                  # API testing script
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create this)
├── .gitignore                     # Git ignore rules
├── README.md                      # This file
├── docs/                          # Place your PDF files here
│   └── your-document.pdf
└── db/                            # Vector database (auto-generated)
```

## 🎯 Usage

### Step 1: Prepare Your Documents

Place your PDF files in the `docs/` folder:

```bash
mkdir docs
# Copy your PDF files to the docs folder
```

### Step 2: Ingest Documents

Run the ingestion script to process PDFs and create the vector database:

```bash
python ingest.py
```

This will:
1. Load all PDFs from the `docs/` folder
2. Split them into chunks
3. Generate embeddings
4. Store them in the ChromaDB vector database

### Step 3: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Step 4: Chat with Your Documents

1. Type your question in the chat input
2. Press Enter to submit
3. View the AI-generated answer
4. Click "📚 View Sources" to see the source document chunks

## ⚙️ Configuration

### Adjusting Retrieval Settings

In the sidebar, you can customize:

- **Number of chunks**: How many document sections to retrieve (1-10)
- **Search type**: 
  - `similarity`: Most similar chunks
  - `mmr`: Maximal Marginal Relevance (diverse results)
  - `similarity_score_threshold`: Filter by similarity score

### Modifying Settings in Code

Edit `config.py` to change:

```python
CHUNK_SIZE = 500           # Size of text chunks
CHUNK_OVERLAP = 50         # Overlap between chunks
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"  # Embedding model
```

## 🧪 Testing

### Test Gemini API Connection

```bash
python test_gemini.py
```

This will list available models and test the API connection.

### Test Document Retrieval

```python
from retriever import search_documents

# Search for relevant chunks
results = search_documents("What is climate change?", k=3)
for doc in results:
    print(doc.page_content)
```

## 📦 Requirements

```
langchain==0.0.350
langchain-community==0.0.9
chromadb==0.4.22
sentence-transformers==2.2.2
huggingface-hub==0.23.0
transformers==4.40.0
pdfminer.six==20231228
streamlit
python-dotenv
google-generativeai
requests
```

## 🔧 Troubleshooting

### Issue: "Database not found"
**Solution**: Run `python ingest.py` first to create the vector database.

### Issue: "GOOGLE_API_KEY not found"
**Solution**: Create a `.env` file with your API key.

### Issue: Model not found errors
**Solution**: Run `python test_gemini.py` to see available models and update `app.py` accordingly.

### Issue: Import errors
**Solution**: Reinstall dependencies:
```bash
pip install -r requirements.txt --upgrade
```

## 🎨 Customization

### Change the AI Model

Edit the model in `app.py`:

```python
llm = GeminiLLM(
    model_name="models/gemini-2.5-pro",  # Use Pro instead of Flash
    temperature=0.7,
    max_tokens=1024  # Increase token limit
)
```

### Add More PDF Formats

Modify `data_loader.py` to support other formats:

```python
if file.endswith(".pdf"):
    loader = PDFMinerLoader(file_path)
elif file.endswith(".docx"):
    loader = Docx2txtLoader(file_path)
```

### Customize the UI

Edit `app.py` to change colors, layout, or add features:

```python
st.set_page_config(
    page_title="My PDF Chat",
    page_icon="📚",
    layout="wide"
)
```

## 📊 Example Questions

Try asking these questions about your documents:

- "What is the main topic of this document?"
- "Summarize the key points"
- "What are the three most important findings?"
- "Explain [specific concept] mentioned in the document"
- "What solutions are proposed?"

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini for the AI model
- LangChain for the framework
- Streamlit for the web interface
- ChromaDB for vector storage
- Sentence Transformers for embeddings

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ using Google Gemini AI**