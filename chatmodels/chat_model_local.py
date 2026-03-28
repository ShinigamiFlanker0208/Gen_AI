import os

os.environ["HF_HOME"]='D:\\Generative AI\\Models\\HF'
os.environ["HF_HUB_READ_TIMEOUT"] = "300"
os.environ["HF_HUB_CONNECT_TIMEOUT"] = "60"
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm=HuggingFacePipeline.from_model_id(
    model_id='deepseek-ai/DeepSeek-R1-Distill-Qwen-7B',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.4,
        max_new_tokens=100
    )
)
model=ChatHuggingFace(llm=llm)

result=model.invoke("What is the capital of India?")
print(result)
