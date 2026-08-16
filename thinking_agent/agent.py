from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import END, START, StateGraph

from thinking_agent.config import settings
from thinking_agent.nodes import next_node, respond, think
from thinking_agent.schemas import ContextSchema, InputSchema, OutputSchema, State

agent = (
    StateGraph(
        State,
        context_schema=ContextSchema,
        input_schema=InputSchema,
        output_schema=OutputSchema,
    )
    .add_node(settings.THINKING_NODE, think)
    .add_node(settings.RESPOND_NODE, respond)
    # Start -> Thinking
    .add_edge(START, settings.THINKING_NODE)
    # Explicitly map the string values returned by next_node to actual node destinations
    .add_conditional_edges(
        settings.THINKING_NODE,
        next_node,
        {
            # "string_returned_by_next_node": target_node
            settings.THINKING_NODE: settings.THINKING_NODE,  # Enables thinking loop
            settings.RESPOND_NODE: settings.RESPOND_NODE,  # Routes to response node
        },
    )
    # Respond -> End
    .add_edge(settings.RESPOND_NODE, END)
    .compile(name="Thinking Agent")
)
