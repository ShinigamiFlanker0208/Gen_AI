from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv(verbose=True)

model=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.5,

    )
result=model.invoke("how are you")
print(result)
