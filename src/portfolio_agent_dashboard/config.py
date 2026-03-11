"""Application settings and LLM provider configuration."""

from dataclasses import dataclass, field
from typing import Optional
import os
import streamlit as st


@dataclass
class Settings:
    api_key: str = ""
    base_url: str = "https://api.deepseek.com/v1"
    model_name: str = "deepseek-chat"
    skip_auth: bool = False
    max_parallel_personas: int = 3
    default_execution_mode: str = "sequential"
    request_timeout_seconds: int = 60
    max_retries: int = 2

    @classmethod
    def from_secrets(cls) -> "Settings":
        try:
            secrets = st.secrets
            return cls(
                api_key=secrets.get("llm", {}).get("api_key", ""),
                base_url=secrets.get("llm", {}).get("base_url", "https://api.deepseek.com/v1"),
                model_name=secrets.get("llm", {}).get("model_name", "deepseek-chat"),
                skip_auth=secrets.get("auth", {}).get("skip_auth", False),
                max_parallel_personas=3,
                default_execution_mode="sequential",
                request_timeout_seconds=60,
                max_retries=2,
            )
        except Exception:
            return cls(
                api_key=os.environ.get("OPENAI_API_KEY", ""),
                base_url=os.environ.get("OPENAI_BASE_URL", "https://api.deepseek.com/v1"),
                model_name=os.environ.get("LLM_MODEL_NAME", "deepseek-chat"),
                skip_auth=os.environ.get("SKIP_AUTH", "").lower() in ("true", "1", "yes"),
            )


_settings: Optional[Settings] = None



def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings.from_secrets()
    return _settings
