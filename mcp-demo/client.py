from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_core.messages import AIMessage
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

MCP_DIR = os.path.dirname(os.path.abspath(__file__))

SYSTEM_PROMPT = (
    "You are a helpful assistant with access to tools. "
    "Always use the available tools to answer questions. Never generate code. "
    "When using tools, pass the correct argument types. "
    "After receiving tool results, always summarize them in plain natural language for the user."
)

def get_last_ai_content(response):
    ai_msgs = [m for m in response['messages'] if isinstance(m, AIMessage) and m.content]
    return ai_msgs[-1].content if ai_msgs else "No response"

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": [os.path.join(MCP_DIR, "mathserver.py")],
                "transport": "stdio"
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )

    tools = await client.get_tools()
    # Use a model with good tool-calling support.
    # If results are inconsistent, try: ollama pull qwen3:8b
    #model = ChatOllama(model="llama3.1:latest")
    model = ChatOllama(model="qwen3:8b")  # Using Qwen3 for better tool-calling performance. Adjust as needed.
    agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)

    math_response = await agent.ainvoke({"messages": [{"role": "user", "content": "What is (5 + 3) X 12 ?"}]})
    print("Math response: ", get_last_ai_content(math_response))

    weather_response = await agent.ainvoke({"messages": [{"role": "user", "content": "What's the weather in Patna ?"}]})
    print("Weather response: ", get_last_ai_content(weather_response))


asyncio.run(main())
