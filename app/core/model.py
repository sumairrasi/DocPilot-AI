# from langchain_qwq import ChatQwen
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(
    model="Qwen/Qwen2-VL-2B-Instruct",
    base_url="http://111.92.62.192:5072/v1",
    api_key="EMPTY"   
)

url = "http://111.92.62.192:5072/v1/chat/completions"