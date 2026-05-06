import os
from langchain_core.documents import Document
from langchain_chroma import Chroma
from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEmbeddings

model=os.environ.get("EMBEDDING_API")

docs_embeddings=HuggingFaceEmbeddings(
    model_name=model,
    model_kwargs={'device':'cuda'}
)

docs = [
    Document(page_content="LangChain makes it easy to work with LLMs."),
    Document(page_content="LangChain is used to build LLM based applications."),
    Document(page_content="Chroma is used to store and search document embeddings."),
    Document(page_content="Embeddings are vector representations of text."),
    Document(page_content="MMR helps you get diverse results when doing similarity search."),
    Document(page_content="LangChain supports Chroma, FAISS, Pinecone, and more."),
]

vector_store=Chroma.from_documents(
    documents=docs,
    embedding=docs_embeddings,
    persist_directory='my_chroma_db2',
    collection_name='retriever_sample'
)

retriever=vector_store.as_retriever(
    search_type='mmr',
    search_kwargs={'k':3,"lambda_mult":0.5}
)

query= "What is langchain?"
results = retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"\n--- Result {i+1} ---")
    print(doc.page_content)
