# In retriever.py
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

# We removed the hardcoded default collection_name
def get_retriever(collection_name, persist_dir='rag_db'):
    """Loads a SPECIFIC collection from an existing ChromaDB and returns the retriever."""
    indexer_model = os.environ.get("EMBEDDING_API")

    docs_embeddings = HuggingFaceEmbeddings(
        model_name=indexer_model,
        model_kwargs={'device': 'cuda'}
    )

    # Dynamically loads the specific video's vector space
    vector_store = Chroma(
        embedding_function=docs_embeddings,
        persist_directory=persist_dir,
        collection_name=collection_name
    )

    return vector_store.as_retriever(search_type='similarity', search_kwargs={"k": 6})