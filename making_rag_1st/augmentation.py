from langchain_core.prompts import PromptTemplate

def get_rag_prompt():
    template = PromptTemplate(
        template="""
        You are a highly accurate data assistant.
        Your task is to answer the user's question ONLY using the provided Context.
        If the answer cannot be found in the Context, you must explicitly say "I don't know". 
        Do not use outside knowledge or make up information.

        ### Context:
        {context}

        ### Question: 
        {question}

        ### Answer:
        """,
        input_variables=["context", "question"],
    )
    return template