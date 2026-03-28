from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from langchain_core.runnables import RunnableBranch,RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser,StrOutputParser
from pydantic import BaseModel,Field
from typing import Literal
load_dotenv()
parser=StrOutputParser()
model1 = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

class Feedback(BaseModel):
    feedback: Literal["positive","negative"] = Field(description="Give the Sentiment of the feedback")

parser2=PydanticOutputParser(pydantic_object=Feedback)


prompt1=PromptTemplate(
    template="classify the following feedback text into a positive and negative feedback \n {feedback} \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions":parser2.get_format_instructions()},
)

classifier_chain=prompt1 | model1 | parser2

prompt2=PromptTemplate(
    template="write an appropriate response to the positive feedback \n {feedback} ",
    input_variables=["feedback"],
)

prompt3=PromptTemplate(
    template="generate an appropriate response to the negative feedback \n {feedback} ",
    input_variables=["feedback"],
)

branch_chain=RunnableBranch(
    (lambda x:x.feedback=='positive',prompt2|model1|parser),
    (lambda x:x.feedback=='negative',prompt3|model1|parser),
    RunnableLambda(lambda x:"could not classify the feedback")
)

chain=classifier_chain | branch_chain

result=chain.invoke({"feedback":"The smartphone is good"})
print(result)
