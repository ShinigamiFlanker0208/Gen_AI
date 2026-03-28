from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.4,
)
model = llm


#1st prompt -> detailed report
template1=PromptTemplate(
    template="write a detailed report on {topic}",
    input_variables=["topic"]
)




# 2nd prompt -> summary
template2=PromptTemplate(
    template="write a 5 line summary on the following text: {text}",
    input_variables=["text"]
)
'''
# prompt1 = template1.format(topic ="AI")
# result1=model.invoke(prompt1)
# prompt2=template2.format(text = result1.content)
# result2=model.invoke(prompt2)
# print(result2.content)

uncomment them for standard string output parser
'''

# MAKINGSTRINGOUTPUTPARSER

parser = StrOutputParser()

chain= template1 | model | parser | template2 | model | parser
result = chain.invoke({"topic": "AI"})
print("\n",result)