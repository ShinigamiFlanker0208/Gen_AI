from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

template1=PromptTemplate(
    template="Generate a 4 line summary of topic {topic}",
    input_variables=["topic"]
)



parser=StrOutputParser()


chain= template1 | model | parser

result=chain.invoke({'topic':'AI'})

print(result)
