from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from langchain_google_genai import ChatGoogleGenerativeAI

from conversation_agent.schemas import State

with open("./conversation_agent/system.md") as fp:
    SYSTEM = SystemMessage(fp.read())


async def call_llm(state: State, config: RunnableConfig) -> State:
    # get params
    model = config["configurable"]["model"]
    max_tokens = config["configurable"]["max_tokens"]
    temperature = config["configurable"]["temperature"]

    # define the llm
    llm = ChatGoogleGenerativeAI(
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
        thinking_level="minimal",
    )

    # return response
    return {"messages": await llm.ainvoke([SYSTEM] + state["messages"])}
