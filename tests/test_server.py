import json
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from json_server_py.config import AppConfig
from json_server_py.server import DB_PATH_ENV, create_app_from_env, run_server


def test_run_server_passes_app_object_without_reload(tmp_path: Path) -> None:
    config = AppConfig(db_path=tmp_path / "db.json")
    app = object()

    with patch("json_server_py.server.uvicorn.run") as uvicorn_run:
        run_server(app, config)

    args, kwargs = uvicorn_run.call_args
    assert args[0] is app
    assert kwargs["reload"] is False


def test_run_server_uses_import_string_with_reload(tmp_path: Path) -> None:
    config = AppConfig(db_path=tmp_path / "db.json", reload=True)

    with patch("json_server_py.server.uvicorn.run") as uvicorn_run:
        run_server(object(), config)

    args, kwargs = uvicorn_run.call_args
    assert args[0] == "json_server_py.server:create_app_from_env"
    assert kwargs["reload"] is True
    assert kwargs["factory"] is True


def test_create_app_from_env_loads_database(tmp_path: Path, monkeypatch) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": []}), encoding="utf-8")
    monkeypatch.setenv(DB_PATH_ENV, str(db_file))

    client = TestClient(create_app_from_env())

    assert client.get("/").json()["resources"] == ["posts"]
