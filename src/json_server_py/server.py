import os
from pathlib import Path

import uvicorn
from fastapi import FastAPI

from json_server_py.app import create_app
from json_server_py.config import AppConfig
from json_server_py.storage import JSONStorage

DB_PATH_ENV = "JSON_SERVER_PY_DB_PATH"


def create_app_from_env() -> FastAPI:
    db_path = os.environ.get(DB_PATH_ENV)
    if not db_path:
        raise RuntimeError(f"{DB_PATH_ENV} environment variable is not set")

    storage = JSONStorage(Path(db_path))
    storage.load()
    return create_app(storage)


def run_server(app: FastAPI, config: AppConfig) -> None:
    if config.reload:
        previous = os.environ.get(DB_PATH_ENV)
        os.environ[DB_PATH_ENV] = str(config.db_path)
        try:
            uvicorn.run(
                "json_server_py.server:create_app_from_env",
                host=config.host,
                port=config.port,
                reload=True,
                factory=True,
            )
        finally:
            if previous is None:
                os.environ.pop(DB_PATH_ENV, None)
            else:
                os.environ[DB_PATH_ENV] = previous
        return

    uvicorn.run(
        app,
        host=config.host,
        port=config.port,
        reload=config.reload,
    )
