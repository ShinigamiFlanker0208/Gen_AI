#the streamlit dashboard
import streamlit as st
import re
from langchain_ollama import OllamaLLM
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Import your custom modules
from indexing import build_vector_store
from retriever import get_retriever
from augmentation import get_rag_prompt

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Local Video RAG", page_icon="🎥", layout="wide")
st.title("🎥 YouTube RAG Assistant")
st.markdown("Powered by Gemma 4 (Local) & LangChain")


# --- HELPER FUNCTION: Extract YouTube ID ---
def get_yt_video_id(url):
    """Extracts the 11-character video ID from standard YouTube URLs."""
    pattern = r'(?:v=|\/)([0-9A-Za-z_-]{11}).*'
    match = re.search(pattern, url)
    return match.group(1) if match else url  # Returns the raw string if no URL pattern matches


# --- SESSION STATE INITIALIZATION ---
# Streamlit re-runs the whole script on every click.
# Session state keeps our data alive between those re-runs.
if "messages" not in st.session_state:
    st.session_state.messages = []
if "is_indexed" not in st.session_state:
    st.session_state.is_indexed = False
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None

# --- SIDEBAR: Video Input & Indexing ---
with st.sidebar:
    st.header("⚙️ Setup")
    yt_url = st.text_input("Paste YouTube URL or Video ID:", placeholder="https://www.youtube.com/watch?v=...")

    if st.button("Index Video", type="primary"):
        if yt_url:
            with st.spinner("Downloading transcript & building vector store..."):
                video_id = get_yt_video_id(yt_url)

                # Create a Chroma-safe dynamic collection name
                dynamic_collection_name = f"yt_{video_id}"

                # 1. Call your indexer with the dynamic name
                store = build_vector_store(video_id, collection_name=dynamic_collection_name)

                if store is not None:
                    # 2. Build the RAG chain using the exact same dynamic name
                    retriever = get_retriever(collection_name=dynamic_collection_name)
                    prompt = get_rag_prompt()

                    llm = OllamaLLM(model="gemma4-local")


                    def format_docs(docs):
                        return "\n\n".join(doc.page_content for doc in docs)



                    st.session_state.rag_chain = (
                            {"context": retriever | format_docs, "question": RunnablePassthrough()}
                            | prompt
                            | llm
                            | StrOutputParser()
                    )

                    st.session_state.is_indexed = True
                    st.success(f"Video indexed into collection: {dynamic_collection_name}!")
                else:
                    st.error("Failed to fetch transcript. It might be disabled for this video.")
        else:
            st.warning("Please enter a URL first.")

# --- MAIN CHAT INTERFACE ---
# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input field
if query := st.chat_input("Ask a question about the video..."):

    # 1. Check if a video has been indexed yet
    if not st.session_state.is_indexed:
        st.warning("👈 Please index a video from the sidebar first!")
    else:
        # 2. Display user message in chat message container
        st.chat_message("user").markdown(query)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": query})

        # 3. Generate and display the assistant's response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Invoke the LangChain pipeline we saved in session state
                response = st.session_state.rag_chain.invoke(query)
                st.markdown(response)

        # 4. Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})