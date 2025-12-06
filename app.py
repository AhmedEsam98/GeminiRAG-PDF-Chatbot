import streamlit as st
import google.generativeai as genai

from langchain.llms.base import LLM
from langchain.chains.retrieval_qa.base import RetrievalQA
from langchain.callbacks.manager import CallbackManagerForLLMRun
from typing import Optional, List

from config import GOOGLE_API_KEY
from retriever import get_retriever

# Configure Gemini API
genai.configure(api_key=GOOGLE_API_KEY)

# Custom LLM wrapper for Google Gemini
class GeminiLLM(LLM):
    model_name: str = "models/gemini-2.5-flash"
    temperature: float = 0.7
    max_tokens: int = 512
    
    class Config:
        extra = "allow"
    
    @property
    def _llm_type(self) -> str:
        return "gemini"
    
    def _call(
        self,
        prompt: str,
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs
    ) -> str:
        try:
            model = genai.GenerativeModel(self.model_name)
            
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.temperature,
                    max_output_tokens=self.max_tokens,
                )
            )
            
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"

def main():
    st.title("📄 Chat with your PDF")

    # Sidebar for settings
    with st.sidebar:
        st.subheader("⚙️ Settings")
        
        # Number of chunks to retrieve
        k = st.slider("Number of chunks to retrieve", min_value=1, max_value=10, value=3)
        
        # Search type
        search_type = st.selectbox(
            "Search type",
            ["similarity", "mmr", "similarity_score_threshold"],
            help="similarity: Most similar chunks | mmr: Diverse results | similarity_score_threshold: Filter by score"
        )
        
        st.divider()
        st.caption("Powered by Google Gemini 2.5 Flash")

    try:
        # Get retriever from the retriever module
        retriever = get_retriever(k=k, search_type=search_type)
    except FileNotFoundError as e:
        st.error(str(e))
        return
    except Exception as e:
        st.error(f"Error loading retriever: {e}")
        return
    
    # Setup LLM - Using Google Gemini 2.5 Flash
    llm = GeminiLLM(
        model_name="models/gemini-2.5-flash",
        temperature=0.7,
        max_tokens=512
    )

    # Setup Chain
    qa = RetrievalQA.from_chain_type(
        llm=llm, 
        chain_type="stuff", 
        retriever=retriever,
        return_source_documents=True
    )

    # Chat Interface
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    res = qa({"query": prompt})
                    answer = res['result']
                    sources = res['source_documents']
                    
                    st.markdown(answer)
                    with st.expander("📚 View Sources"):
                        for i, doc in enumerate(sources, 1):
                            st.write(f"**Source {i}:** {doc.metadata.get('source', 'Unknown')}")
                            st.write(doc.page_content)
                            st.divider()
                    
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                except Exception as e:
                    st.error(f"An error occurred: {e}")

if __name__ == '__main__':
    main()