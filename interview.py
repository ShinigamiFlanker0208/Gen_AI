from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from sympy.physics.units import temperature

load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field

model= ChatGoogleGenerativeAI(
    model='gemini-3.5-flash',
    temperature=0.3
)

class article(BaseModel):
    title: str = Field(description="Name of the person")
    number: int = Field(description="Age of the person")

parser=PydanticOutputParser(pydantic_object=article)

template = PromptTemplate(
    template='Get the title of the article and most important stat number  from the article \n{format_instructions}',
    input_variables = [],
    partial_variables = {'format_instructions': parser.get_format_instructions()},)

chain=template | model | parser

result=chain.invoke('According to Bloomberg, the quake measured 8.1 in magnitude, triggering tsunami warnings, damaging buildings and forcing evacuations in several areas. Reuters, citing the German Research Centre for Geosciences (GFZ), reported that the earthquake was measured at 7.8 magnitude at one of the country')
print(result)
