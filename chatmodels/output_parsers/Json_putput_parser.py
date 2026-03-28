from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser

model=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.4,
)
st_parser = StrOutputParser()
parser = JsonOutputParser()
template=PromptTemplate(
    template="Give me the name and the city of a fictional person.\n{format_instructions}",
	input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)
chain= template | model | st_parser | parser

result=chain.invoke({})
print(result['name'])
print(type(result))