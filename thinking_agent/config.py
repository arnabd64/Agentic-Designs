from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # paths to system prompts
    THINKING_PROMPT_PATH: str = "./thinking_agent/prompts/thinking.md"
    RESPOND_PROMPT_PATH: str = "./thinking_agent/prompts/respond.md"
    HUMAN_PROMPT_PATH: str = "./thinking_agent/prompts/human.md"

    # Nodes
    THINKING_NODE: str = "Thinking"
    RESPOND_NODE: str = "Respond"

    @property
    def thinking_prompt(self) -> str:
        with open(self.THINKING_PROMPT_PATH) as fp:
            return fp.read()

    @property
    def respond_prompt(self) -> str:
        with open(self.RESPOND_PROMPT_PATH) as fp:
            return fp.read()

    @property
    def human_prompt(self) -> str:
        with open(self.HUMAN_PROMPT_PATH) as fp:
            return fp.read()


settings = Settings()
