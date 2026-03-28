from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage,SystemMessage
load_dotenv()

model = ChatGoogleGenerativeAI(
    model='gemini-3-flash-preview'
)
chat_history=[]
while True:
    user_input = input("User: ")
    print("\n")
    chat_history.append(user_input)
    if user_input == "exit":
        break
    response = model.invoke(chat_history)
    chat_history.append(response)
    print("Assistant:", response.content)
    print("\n")

print(chat_history)