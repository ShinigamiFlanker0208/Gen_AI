from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import  StrOutputParser

from langchain_core.output_parsers  import StructuredOutputParser, ResponseSchema

model=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.4,
)


st_parser = StrOutputParser()

schema = [ResponseSchema(
    name="fact_1",
    description="Fact about a sport",

),
ResponseSchema(
    name="fact_2",
    description="Fact about a sport",)
]

parser= StructuredOutputParser.from_response_schemas(schema)
template=PromptTemplate(
    template="Give me 2 facts about the sport {sport}\n{format_instructions}",
    input_variables=["sport"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)
prompt=template.format(sport="cricket")

chain= template | model | st_parser | parser

result=chain.invoke({'sport': 'cricket'})
print(result)
