import operator
from typing import Annotated, Optional, TypedDict

from pydantic import BaseModel, Field


class Thought(BaseModel):
    id: int = Field(description="Chronological Order of Thought")
    thought: str = Field(description="Thought or Reasioning for the Topic")
    is_complete: bool = Field(
        default=False,
        description="Set to True if the agent has enough thoughts to respond",
    )
    note: Optional[str] = Field(None, description="What to do for the next Turn")


class State(TypedDict):
    topic: str
    response: str
    thoughts: Annotated[list[Thought], operator.add]
    is_complete: bool


class InputSchema(BaseModel):
    topic: str
    is_complete: bool = False


class OutputSchema(BaseModel):
    response: str


class ContextSchema(BaseModel):
    model: str
    max_tokens: int = 4096
    temperature: float = 0.5
    max_thinking_steps: int = 5
