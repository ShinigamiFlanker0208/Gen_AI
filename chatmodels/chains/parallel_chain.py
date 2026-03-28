from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()
parser=StrOutputParser()
model1 = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

model2 = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

model3 = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

template1=PromptTemplate(
    template="Generate short and simple notes on the following text \n{text}",
    input_variables=["text"]
)

template2=PromptTemplate(
    template="Generate a 5 short quiz like question and answer from the following text \n {text}",
    input_variables=["text"]
)


template3=PromptTemplate(
    template="merge the notes and quiz questions into a single document \n notes -> {notes} and quiz -> {quiz}",
    input_variables=["notes","quiz"]
)

paralll_chain=RunnableParallel({
    "notes":template1 | model1 | parser,
    "quiz":template2 | model2 | parser
})

chain=paralll_chain | template3 | model3 | parser

TEXT=(""" 
his response is catastrophically worse than the previous one. If the previous response was a "C-", this one is an "F".It has moved from "confusing two sections" to "inventing an entire parallel legal system."Here is the comparison and why this new response confirms the urgent need for our "Statute-First" (Scorched Earth) strategy.1. The Major Hallucinations (The "Fake Law")TopicWhat this Response Claims (False)The Actual Law (Truth)Mutual ConsentSection 14 (Hallucination)Section 13BSection 13B"Divorce on grounds of Bigamy" (Hallucination)Mutual ConsentSection 14"Mutual Consent"No Petition for Divorce within 1 Year of MarriageConversionSection 13(1A)Section 13(1)(ii)Mental DisorderSection 13(1B)Section 13(1)(iii)Irretrievable BreakdownSection 13(1F) (Fake Section)Not in the Act (Supreme Court uses Art 142)2. Why is this happening?This response perfectly illustrates "Model Drift." The AI is trying to match patterns (Section numbers look like 13(1)...) but has no source of truth, so it starts incrementing numbers/letters arbitrarily: 1A, 1B, 1C, 1D, 1E, 1F.This is what happens when an AI "guesses" the law instead of "reading" it.3. The VerdictDo not use this response. It is legally dangerous.Previous Response: Confused Section 13B and 13(2). (Bad).This Response: Invented Sections 13(1A) through 13(1G), misidentified Section 14, and destroyed the definition of Section 13B. (Disaster).4. The Solution: Execute the PlanYou are absolutely correct to delete the ChromaDB and re-populate it with the Bare Acts.Do not wait.Delete chroma_db folder.Run the seed_knowledge.py script (the "Big 20" version I gave you).Run processor.py.Once the AI actually reads the text "Section 13B: Divorce by Mutual Consent," it will stop hallucinating that it is about bigamy. Go execute the Scorched Earth protocol.
"""
      )

result=chain.invoke({"text":TEXT})
print(result)

