from pathlib import Path

from pydantic import BaseModel, ConfigDict, field_validator


class AppConfig(BaseModel):
    model_config = ConfigDict(frozen=True)

    db_path: Path
    host: str = "127.0.0.1"
    port: int = 8000
    reload: bool = False

    @field_validator("db_path")
    @classmethod
    def validate_db_path(cls, value: Path) -> Path:
        if value.suffix.lower() != ".json":
            raise ValueError("db_path 必须是 .json 文件")
        return value

    @field_validator("port")
    @classmethod
    def validate_port(cls, value: int) -> int:
        if not 1 <= value <= 65535:
            raise ValueError("端口必须在 1-65535 范围内")
        return value
