from langchain_classic.chains.question_answering.map_reduce_prompt import messages
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage,SystemMessage
load_dotenv()

model = ChatGoogleGenerativeAI(
    model='gemini-3-flash-preview'
)

chat_history=[
    SystemMessage(content="You are a helpful research assistant.")]

while True:
    user_input = input("User: ")
    print("\n")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == "exit":
        break
    response = model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print("Assistant:", response)
    print("\n")

print(chat_history)
