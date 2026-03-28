from langchain_core.prompts import PromptTemplate,load_prompt
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model='gemini-3-flash-preview'
)



paper_title =st.selectbox("Select Paper Title",["YOLOv8-Based Real-Time Fire and Smoke Detection in CCTV Surveillance","Other","Third Option"])
paper_authors =st.selectbox("Select Authors",["Author 1","Author 2","Author 3"])
paper_year =st.selectbox("Select Year",["2023","2024","2025"])
paper_abstract =st.text_area("Enter Abstract",["Enter Abstract"])
paper_intro =st.text_area("Enter Introduction",["Enter Introduction"])
paper_method =st.text_area("Enter Methodology",["Enter Methodology"])
paper_results =st.text_area("Enter Results",["Enter Results"])
paper_conclusion =st.text_area("Enter Conclusion",["Enter Conclusion"])
paper_tables_figures =st.text_area("Enter Tables and Figures",["Enter Tables and Figures"])
paper_full_text =st.text_area("Full Text")






# loading the prompt
template = load_prompt(r"chatmodels/prompts/research_paper_analysis.json")

# filling the placeholders
prompt_template =(
    {
        "paper_title": paper_title,
        "paper_authors": paper_authors,
        "paper_year": paper_year,
        "paper_abstract": paper_abstract,
        "paper_intro": paper_intro,
        "paper_method": paper_method,
        "paper_results": paper_results,
        "paper_conclusion": paper_conclusion,
        "paper_tables_figures": paper_tables_figures,
        "paper_full_text": paper_full_text
    }
)
st.header("Researcher")

if st.button("Generate Summary"):
    chain=template | model
    result=chain.invoke(prompt_template)
    st.write(result)