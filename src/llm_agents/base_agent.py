# src/llm_agents/base_agent.py

from abc import ABC, abstractmethod
from typing import Dict


class BaseLLMAgent(ABC):
    """
    Base interface for all LLM agents.
    Each must implement:
      - extract_fields(text, meta) -> Dict
      - summarize(text, meta) -> Dict
    """

    name: str = "base"

    @abstractmethod
    def extract_fields(self, text: str, meta: Dict | None = None) -> Dict:
        ...

    @abstractmethod
    def summarize(self, text: str, meta: Dict | None = None) -> Dict:
        ...
