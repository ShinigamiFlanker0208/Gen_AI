from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser,PydanticOutputParser
from pydantic import BaseModel,Field
model=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.4,
)
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(description="Age of the person")
    city: str = Field(description="City of the person")


parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Give me information about a fictional person with name \n{format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)


chain = template | model | parser

result = chain.invoke({})
print(result)
