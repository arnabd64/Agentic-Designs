from typing import Annotated, TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages
from pydantic import BaseModel, Field


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


class ContextSchema(BaseModel):
    model: str = Field(description="Name of the Gemini or Gemma Model")
    max_tokens: int = Field(description="Number of tokens model is allowed to generate")
    temperature: float = Field(description="Randomness of the model's generation")
