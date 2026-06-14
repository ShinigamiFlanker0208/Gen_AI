import os
from dotenv import load_dotenv
from langchain_community.llms import LlamaCpp
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
from indexing import build_vector_store
from retriever import query_database
from augmentation import get_rag_prompt

load_dotenv()

gemma_folder = os.environ.get("GEMMA_API")
model_path = os.path.join(gemma_folder, "gemma-4-E4B-it-Q4_K_M.gguf")

llm = Ollama(model="gemma4-local")

retriever = query_database()
prompt = get_rag_prompt()

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# ==========================================
# PARALLEL RAG PIPELINE
# ==========================================

# 1. First, we define a step that retrieves the raw documents
#    and passes the question through simultaneously.
setup_and_retrieval = RunnableParallel(
    {"raw_docs": retriever, "question": RunnablePassthrough()}
)

# 2. Next, we build the generation path. It formats the raw_docs,
#    drops them into the prompt, and sends it to the LLM.
generation_chain = (
    {
        "context": lambda x: format_docs(x["raw_docs"]),
        "question": lambda x: x["question"]
    }
    | prompt
    | llm
    | StrOutputParser()
)

# 3. Finally, we combine them. This master chain will output a dictionary
#    containing BOTH the final answer AND the original source chunks.
#    The RunnablePassthrough here ensures the raw_docs flow to the end output.
master_chain = setup_and_retrieval | RunnableParallel(
    {
        "answer": generation_chain,
        "source_chunks": lambda x: x["raw_docs"]
    }
)