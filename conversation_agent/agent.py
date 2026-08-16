from langgraph.graph.state import END, START, StateGraph

from conversation_agent.nodes import call_llm
from conversation_agent.schemas import ContextSchema, State

agent = (
    StateGraph(State, context_schema=ContextSchema)
    .add_node("call_llm", call_llm)
    .add_edge(START, "call_llm")
    .add_edge("call_llm", END)
    .compile(name="Conversation Agent")
)
