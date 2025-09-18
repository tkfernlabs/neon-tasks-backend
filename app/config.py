import json
from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator

class Settings(BaseSettings):
    database_url: str | None = None
    cors_origins: List[str] = ["*"]
    port: int = 8000

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors(cls, v):
        if v is None:
            return ["*"]
        if isinstance(v, str):
            s = v.strip()
            if not s:
                return ["*"]
            if s.startswith("["):
                try:
                    arr = json.loads(s)
                    if isinstance(arr, list):
                        return arr
                except Exception:
                    pass
            return [part.strip() for part in s.split(",") if part.strip()]
        return v

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_prefix = ""

settings = Settings()
