from dotenv import load_dotenv
from langgraph.graph import MessageState
from langgraph.prebuilt import ToolNode
from react import tools, llm

load_dotenv()

SYSTEM_MESSAGE = """
You are a helpful assistant that can use tools to answer questions.
"""
def run_reasoning_agent(state: MessageState) -> MessageState:
    """
    Run the agent reasoning node.
    """
    response = llm.invoke([{"role": "System", "content": SYSTEM_MESSAGE}, *state["message"]])
    return {"messages": [response]}

tool_node = ToolNode(tools)
