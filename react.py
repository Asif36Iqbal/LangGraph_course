from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch

load_dotenv()

@tool
def triple(num: float) -> float:
    """
    param num: a number to triple
    returns: the triple of the input number
    """
    return num * 3

tools = [TavilySearch(max = 3), triple]

llm = ChatOllama(model="qwen3.5:4b", temperature=0,num_ctx=8192,).bind_tools(tools)