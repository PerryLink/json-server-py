import json
from pathlib import Path

import pytest

from json_server_py.exceptions import DataValidationError, StorageError
from json_server_py.storage import JSONStorage


def test_storage_loads_valid_database(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1, "title": "hello"}]}),
        encoding="utf-8",
    )

    storage = JSONStorage(db_file)
    storage.load()

    assert storage.list_resources() == ["posts"]
    assert storage.get_collection("posts")[0]["title"] == "hello"


def test_storage_rejects_invalid_top_level(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text("[]", encoding="utf-8")

    storage = JSONStorage(db_file)

    with pytest.raises(DataValidationError, match="顶层 JSON 必须是 object"):
        storage.load()


def test_storage_rejects_missing_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": [{"title": "hello"}]}), encoding="utf-8")

    storage = JSONStorage(db_file)

    with pytest.raises(DataValidationError, match="缺失 id"):
        storage.load()


def test_storage_rejects_duplicate_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1}, {"id": "1"}]}),
        encoding="utf-8",
    )

    storage = JSONStorage(db_file)

    with pytest.raises(DataValidationError, match="重复 id"):
        storage.load()


def test_storage_rejects_invalid_id_type(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": None, "title": "hello"}]}),
        encoding="utf-8",
    )

    storage = JSONStorage(db_file)

    with pytest.raises(DataValidationError, match="非法 id"):
        storage.load()


def test_storage_reports_missing_file() -> None:
    storage = JSONStorage(Path("missing.json"))

    with pytest.raises(StorageError, match="JSON 文件不存在"):
        storage.load()


def test_storage_reports_invalid_json(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text("{invalid", encoding="utf-8")

    storage = JSONStorage(db_file)

    with pytest.raises(StorageError, match="JSON 解析失败"):
        storage.load()


def test_storage_saves_changes(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": [{"id": 1, "title": "hello"}]}), encoding="utf-8")

    storage = JSONStorage(db_file)
    storage.load()
    storage.get_collection("posts")[0]["title"] = "updated"
    storage.save()

    reloaded = json.loads(db_file.read_text(encoding="utf-8"))
    assert reloaded["posts"][0]["title"] == "updated"
