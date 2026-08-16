from langgraph.graph.state import StateGraph, START, END
from conversation_agent.schemas import State, ContextSchema
from conversation_agent.nodes import call_llm

agent = (
    StateGraph(State, context_schema=ContextSchema)
    .add_node("call_llm", call_llm)
    .add_edge(START, "call_llm")
    .add_edge("call_llm", END)
    .compile(name="Conversation Agent")
)