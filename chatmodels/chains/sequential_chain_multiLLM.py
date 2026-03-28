from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import StrOutputParser


load_dotenv()
parser=StrOutputParser()
model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

template1=PromptTemplate(
    template="Generate a report over the topic {topic}",
    input_variables=["topic"]
)

template2=PromptTemplate(
    template="Generate a 5 pointer summary of the report \n {text}",
    input_variables=["text"]
)

chain= template1 | model | parser | template2 | model | parser

result=chain.invoke({"topic":"Which is better BJP or Congress"})
print(result)