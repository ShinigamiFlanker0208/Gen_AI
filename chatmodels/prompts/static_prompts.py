from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model='gemini-3-flash-preview'
)
st.header("Researcher")
user_input = st.text_input("Enter your prompt here")

if st.button('Summary'):
    st.text('Some random text')
    result=model.invoke(user_input)
    st.write(result.content)