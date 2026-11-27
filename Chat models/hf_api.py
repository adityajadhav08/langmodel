# from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint

# from dotenv import load_dotenv      

# load_dotenv()

# llm=HuggingFaceEndpoint(
#     repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation"
# )

# model= ChatHuggingFace(llm=llm)

# model_response=model.invoke("What is the capital of France?")

# print(model_response.content)



from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm)


model_response = model.invoke("What is the capital of France?")

print(model_response.content)
