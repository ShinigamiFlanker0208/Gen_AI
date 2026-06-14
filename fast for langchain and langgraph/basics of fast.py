from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app= FastAPI(title="fast for langchain and langgraph")

class DataInput(BaseModel):
    text: str

class DataOutput(BaseModel):
    Title:str
    Author:str
    Inference:str

def run_llm_agent_pipeline(text:str) -> dict:
    return{
        "Title": text,
        "Author": text,
        "Inference": text,
    }
@app.post("/process-paper", response_model=DataOutput)
async def process_paper(data: DataInput):
    try:
        ai_result= run_llm_agent_pipeline(data.text)
        return ai_result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
