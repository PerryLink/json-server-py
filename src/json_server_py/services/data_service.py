from copy import deepcopy
from typing import Any

from json_server_py.exceptions import ConflictError, ItemNotFoundError
from json_server_py.models import Record
from json_server_py.services.resource_service import ResourceService
from json_server_py.storage import JSONStorage
from json_server_py.utils.validators import normalize_id, validate_id_value


class DataService:
    def __init__(self, storage: JSONStorage) -> None:
        self.storage = storage
        self.resource_service = ResourceService(storage)

    def list_items(
        self,
        resource: str,
        *,
        filters: dict[str, str] | None = None,
        sort_by: str | None = None,
        order: str = "asc",
        limit: int | None = None,
        page: int | None = None,
    ) -> list[Record]:
        self.resource_service.ensure_resource_exists(resource)
        items = self.storage.snapshot_collection(resource)

        if filters:
            items = [
                item for item in items
                if all(str(item.get(key)) == value for key, value in filters.items())
            ]

        if order not in {"asc", "desc"}:
            raise ValueError("_order 只能是 asc 或 desc")

        if sort_by is not None:
            items.sort(key=lambda item: (item.get(sort_by) is None, str(item.get(sort_by))))
            if order == "desc":
                items.reverse()

        if page is not None and page < 1:
            raise ValueError("_page 必须大于等于 1")
        if limit is not None and limit < 1:
            raise ValueError("_limit 必须大于等于 1")

        if limit is not None:
            current_page = page or 1
            start = (current_page - 1) * limit
            end = start + limit
            items = items[start:end]
        elif page is not None:
            raise ValueError("使用 _page 时必须同时提供 _limit")

        return items

    def get_item(self, resource: str, item_id: str) -> Record:
        _, item = self._find_item_entry(resource, item_id)
        return deepcopy(item)

    def create_item(self, resource: str, payload: dict[str, Any]) -> Record:
        self.resource_service.ensure_resource_exists(resource)
        self._ensure_payload_is_object(payload)

        collection = self.storage.get_collection(resource)
        new_item = dict(payload)

        if "id" not in new_item:
            new_item["id"] = self._generate_next_id(collection)
        else:
            validate_id_value(new_item["id"])
            if self._has_id(collection, new_item["id"]):
                raise ConflictError(f"记录 id 冲突: {new_item['id']}")

        collection.append(new_item)
        self.storage.save()
        return deepcopy(new_item)

    def update_item(self, resource: str, item_id: str, payload: dict[str, Any]) -> Record:
        self._ensure_payload_is_object(payload)
        collection = self.storage.get_collection(resource)
        index, existing_item = self._find_item_entry(resource, item_id)
        normalized_item_id = normalize_id(item_id)

        if "id" in payload:
            validate_id_value(payload["id"])
            if normalize_id(payload["id"]) != normalized_item_id:
                raise ValueError("请求体中的 id 必须与路径参数一致")

        updated_item = dict(payload)
        updated_item["id"] = existing_item["id"]
        collection[index] = updated_item
        self.storage.save()
        return deepcopy(updated_item)

    def patch_item(self, resource: str, item_id: str, payload: dict[str, Any]) -> Record:
        self._ensure_payload_is_object(payload)
        collection = self.storage.get_collection(resource)
        index, existing_item = self._find_item_entry(resource, item_id)
        normalized_item_id = normalize_id(item_id)

        if "id" in payload:
            validate_id_value(payload["id"])
            if normalize_id(payload["id"]) != normalized_item_id:
                raise ValueError("请求体中的 id 必须与路径参数一致")

        patched_item = dict(existing_item)
        patched_item.update(payload)
        patched_item["id"] = existing_item["id"]
        collection[index] = patched_item
        self.storage.save()
        return deepcopy(patched_item)

    def delete_item(self, resource: str, item_id: str) -> None:
        collection = self.storage.get_collection(resource)
        index, _ = self._find_item_entry(resource, item_id)
        collection.pop(index)
        self.storage.save()

    def _find_item_entry(self, resource: str, item_id: str) -> tuple[int, Record]:
        self.resource_service.ensure_resource_exists(resource)
        normalized_item_id = normalize_id(item_id)

        for index, item in enumerate(self.storage.get_collection(resource)):
            if normalize_id(item["id"]) == normalized_item_id:
                return index, item

        raise ItemNotFoundError(f"记录不存在: {item_id}")

    def _has_id(self, collection: list[Record], item_id: Any) -> bool:
        normalized_item_id = normalize_id(item_id)
        return any(normalize_id(item["id"]) == normalized_item_id for item in collection)

    def _generate_next_id(self, collection: list[Record]) -> int:
        integer_ids = []
        for item in collection:
            item_id = item.get("id")
            if isinstance(item_id, bool):
                continue
            if isinstance(item_id, int):
                integer_ids.append(item_id)

        if not integer_ids:
            candidate = 1
        else:
            candidate = max(integer_ids) + 1

        while self._has_id(collection, candidate):
            candidate += 1

        return candidate

    def _ensure_payload_is_object(self, payload: Any) -> None:
        if not isinstance(payload, dict):
            raise ValueError("请求体必须是 object")
