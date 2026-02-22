from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor
from langchain.agents import create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools.search import web_search
from tools.calculator import calculator
from tools.weather_api import open_meteo_weather


def build_agent():

    llm = ChatOllama(
        model="llama3.1",
        temperature=0.5
    )

    tools = [
    calculator,
    open_meteo_weather,
    web_search]

    prompt = ChatPromptTemplate.from_messages([
        ("system", """
You are a helpful AI assistant.

Rules:
1. Always use tools when needed.
2. Execute tool calls properly.
3. Return final natural language answer only.
4. Do not output tool call JSON or planning text.
5. Do not repeat tool invocation format.

Available tools:
- calculator → math computations
- open_meteo_weather →  weather questions
- search tool → web search

"""
         ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])

    agent = create_tool_calling_agent(llm, tools, prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False
    )