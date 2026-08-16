from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableConfig
from langchain_google_genai import ChatGoogleGenerativeAI

from thinking_agent.config import settings
from thinking_agent.schemas import State, Thought


def _build_model(config: RunnableConfig):
    # get the model params
    model: str = config["configurable"]["model"]
    max_tokens: int = config["configurable"]["max_tokens"]
    temperature: float = config["configurable"]["temperature"]

    # define llm
    llm = ChatGoogleGenerativeAI(
        model=model, max_tokens=max_tokens, temperature=temperature
    )

    return llm


def _flatten_thoughts(thoughts: list[Thought]) -> str:
    if len(thoughts) == 0:
        return "No Previous Thoughts"

    return "\n\n".join(
        [
            f"# ID: {t.id}\n## Thought\n{t.thought}\n## Next Step\n{t.note}"
            for t in thoughts
        ]
    )


async def think(state: State, config: RunnableConfig) -> State:
    # get llm
    llm = _build_model(config)

    # build chain
    chain = ChatPromptTemplate.from_messages(
        [("system", settings.thinking_prompt), ("human", settings.human_prompt)]
    ) | llm.with_structured_output(Thought)

    # flatten previous thoughts
    previous_thoughts: str = _flatten_thoughts(state["thoughts"])

    # run the chain
    response: Thought = await chain.ainvoke(
        {"topic": state["topic"], "thoughts": previous_thoughts}
    )

    return {"thoughts": [response], "is_complete": response.is_complete}


async def respond(state: State, config: RunnableConfig) -> State:
    # get llm
    llm = _build_model(config)

    # build chain
    chain = (
        ChatPromptTemplate.from_messages(
            [("system", settings.respond_prompt), ("human", settings.human_prompt)]
        )
        | llm
        | StrOutputParser()
    )

    # flatten previous thoughts
    previous_thoughts: str = _flatten_thoughts(state["thoughts"])

    # get response
    response: str = await chain.ainvoke(
        {"topic": state["topic"], "thoughts": previous_thoughts}
    )

    return {"response": response}


def next_node(state: State, config: RunnableConfig) -> str:
    # reached maximum thinking turns
    if len(state["thoughts"]) >= config["configurable"]["max_thinking_steps"]:
        return settings.RESPOND_NODE

    # model has concluded that no more thinking is needed
    if state["is_complete"]:
        return settings.RESPOND_NODE

    return settings.THINKING_NODE
