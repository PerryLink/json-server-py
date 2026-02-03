from pathlib import Path
from typing import Annotated

import typer
from pydantic import ValidationError

from json_server_py.app import create_app
from json_server_py.config import AppConfig
from json_server_py.exceptions import StorageError
from json_server_py.server import run_server
from json_server_py.storage import JSONStorage
from json_server_py.utils.console import print_error, print_startup_message

app = typer.Typer(add_completion=False, pretty_exceptions_enable=False)


@app.command()
def main(
    db: Annotated[
        Path | None,
        typer.Option("--db", "-d", help="Path to the JSON database file."),
    ] = None,
    host: Annotated[
        str,
        typer.Option(help="Host to bind the server to."),
    ] = "127.0.0.1",
    port: Annotated[
        int,
        typer.Option(help="Port to bind the server to."),
    ] = 8000,
    reload: Annotated[
        bool,
        typer.Option(help="Enable auto reload for development."),
    ] = False,
) -> None:
    db_path = db or Path(typer.prompt("请输入 JSON 文件路径"))

    try:
        config = AppConfig(db_path=db_path, host=host, port=port, reload=reload)
        storage = JSONStorage(config.db_path)
        storage.load()
    except ValidationError as exc:
        print_error(exc.errors()[0]["msg"])
        raise typer.Exit(code=1) from None
    except StorageError as exc:
        print_error(str(exc))
        raise typer.Exit(code=1) from None

    print_startup_message(
        db_path=str(config.db_path),
        host=config.host,
        port=config.port,
        resources=storage.list_resources(),
    )
    fastapi_app = create_app(storage)
    run_server(fastapi_app, config)


if __name__ == "__main__":
    app()
