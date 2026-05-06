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

documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]

vector_store=Chroma.from_documents(
    documents=documents,
    embedding=docs_embeddings,
    persist_directory='my_chroma_db2',
    collection_name='retriever_sample'
)


retriever=vector_store.as_retriever(search_kwargs={"k": 2})

query="What is Chroma used for?"
results=retriever.invoke(query)

for i , doc in enumerate(results):
    print(f"\n---result{i+1}")
    print(doc.page_content)