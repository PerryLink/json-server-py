import json
from pathlib import Path

from fastapi.testclient import TestClient

from json_server_py.app import create_app
from json_server_py.storage import JSONStorage


def build_client(db_file: Path) -> TestClient:
    storage = JSONStorage(db_file)
    storage.load()
    app = create_app(storage)
    return TestClient(app)


def test_get_collection_and_item(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1, "title": "hello"}]}),
        encoding="utf-8",
    )

    client = build_client(db_file)

    response = client.get("/posts")
    assert response.status_code == 200
    assert response.json()[0]["title"] == "hello"

    response = client.get("/posts/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_list_items_supports_filter_sort_and_pagination(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps(
            {
                "posts": [
                    {"id": 1, "title": "hello", "content": "b"},
                    {"id": 2, "title": "world", "content": "a"},
                    {"id": 3, "title": "hello", "content": "c"},
                ]
            }
        ),
        encoding="utf-8",
    )

    client = build_client(db_file)

    filter_response = client.get("/posts", params={"title": "hello"})
    assert filter_response.status_code == 200
    assert [item["id"] for item in filter_response.json()] == [1, 3]

    sort_response = client.get("/posts", params={"_sort": "content", "_order": "desc"})
    assert sort_response.status_code == 200
    assert [item["id"] for item in sort_response.json()] == [3, 1, 2]

    page_response = client.get("/posts", params={"_limit": 1, "_page": 2, "_sort": "id"})
    assert page_response.status_code == 200
    assert [item["id"] for item in page_response.json()] == [2]


def test_post_put_patch_delete_flow(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": []}), encoding="utf-8")

    client = build_client(db_file)

    create_response = client.post("/posts", json={"title": "created", "content": "v1"})
    assert create_response.status_code == 201
    assert create_response.json()["id"] == 1

    update_response = client.put("/posts/1", json={"id": 1, "title": "updated", "content": "v2"})
    assert update_response.status_code == 200
    assert update_response.json()["title"] == "updated"

    patch_response = client.patch("/posts/1", json={"content": "patched"})
    assert patch_response.status_code == 200
    assert patch_response.json() == {"id": 1, "title": "updated", "content": "patched"}

    delete_response = client.delete("/posts/1")
    assert delete_response.status_code == 204

    missing_response = client.get("/posts/1")
    assert missing_response.status_code == 404


def test_returns_409_for_conflicting_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1, "title": "hello"}]}),
        encoding="utf-8",
    )

    client = build_client(db_file)

    response = client.post("/posts", json={"id": 1, "title": "duplicate"})
    assert response.status_code == 409


def test_post_generates_id_without_conflicting_with_string_ids(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": "1", "title": "existing"}]}),
        encoding="utf-8",
    )

    client = build_client(db_file)

    response = client.post("/posts", json={"title": "created"})

    assert response.status_code == 201
    assert response.json()["id"] == 2
    ids = [str(item["id"]) for item in client.get("/posts").json()]
    assert len(ids) == len(set(ids))


def test_returns_400_for_mismatched_put_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1, "title": "hello"}]}),
        encoding="utf-8",
    )

    client = build_client(db_file)

    response = client.put("/posts/1", json={"id": 2, "title": "updated"})
    assert response.status_code == 400


def test_returns_400_for_invalid_post_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": []}), encoding="utf-8")

    client = build_client(db_file)

    response = client.post("/posts", json={"id": None, "title": "created"})
    assert response.status_code == 400


def test_patch_preserves_id_and_rejects_mismatched_id(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(
        json.dumps({"posts": [{"id": 1, "title": "hello", "content": "first"}]}),
        encoding="utf-8",
    )

    client = build_client(db_file)

    response = client.patch("/posts/1", json={"id": 2, "content": "patched"})
    assert response.status_code == 400


def test_list_items_rejects_invalid_query_options(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text(json.dumps({"posts": [{"id": 1, "title": "hello"}]}), encoding="utf-8")

    client = build_client(db_file)

    response = client.get("/posts", params={"_order": "sideways"})
    assert response.status_code == 400

    response = client.get("/posts", params={"_page": 1})
    assert response.status_code == 400
