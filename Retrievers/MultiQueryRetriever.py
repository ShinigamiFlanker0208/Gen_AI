import os
from langchain_core.documents import Document
from langchain_chroma import Chroma
from dotenv import load_dotenv
load_dotenv()
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEndpoint

# This will automatically use the HUGGINGFACEHUB_API_TOKEN from your .env
llm = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.3", # A great, free, smart model
    task="text-generation",
    temperature=0.1,
)

# Then pass it right into your retriever just like before!
retriever_from_llm = MultiQueryRetriever.from_llm(
    retriever=vector_store.as_retriever(),
    llm=llm
)