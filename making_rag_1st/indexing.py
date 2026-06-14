# In indexing.py
import os
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()


# We removed the hardcoded default collection_name
def build_vector_store(video_id, collection_name, persist_dir='rag_db'):
    """Fetches YouTube transcript and builds a persisted Chroma vector store."""
    indexer_model = os.environ.get("EMBEDDING_API")

    try:
        fetched_transcript = YouTubeTranscriptApi().fetch(video_id, languages=['en'])
        transcript_list = fetched_transcript.to_raw_data()
        transcript = " ".join(chunk["text"] for chunk in transcript_list)
        print(f"Transcript fetched for video {video_id}.")
    except TranscriptsDisabled:
        print("Transcripts disabled for this video.")
        return None

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([transcript])

    docs_embeddings = HuggingFaceEmbeddings(
        model_name=indexer_model,
        model_kwargs={'device': 'cuda'}
    )

    # Now it dynamically uses whatever name we pass from app.py
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=docs_embeddings,
        persist_directory=persist_dir,
        collection_name=collection_name
    )

    print(f"Vector store successfully built in collection: {collection_name}")
    return vector_store