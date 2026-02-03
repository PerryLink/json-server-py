from fastapi import FastAPI

from json_server_py.routes import create_resource_router
from json_server_py.storage import JSONStorage


def create_app(storage: JSONStorage) -> FastAPI:
    app = FastAPI(title="json-server-py")
    app.include_router(create_resource_router(storage))
    return app
