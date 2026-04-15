import json
from pathlib import Path

from fastapi.testclient import TestClient

from json_server_py.app import create_app
from json_server_py.storage import JSONStorage


def test_app_factory_registers_root_and_health(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": []}), encoding="utf-8")

    storage = JSONStorage(db_file)
    storage.load()
    client = TestClient(create_app(storage))

    root_response = client.get("/")
    assert root_response.status_code == 200
    assert root_response.json() == {
        "name": "json-server-py",
        "version": "0.1.0",
        "resources": ["posts"],
    }

    health_response = client.get("/_health")
    assert health_response.status_code == 200
    assert health_response.json() == {"status": "ok"}
