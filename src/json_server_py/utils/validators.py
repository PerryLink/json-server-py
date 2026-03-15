from json_server_py.exceptions import DataValidationError
from json_server_py.models import Database


def normalize_id(value: object) -> str:
    validate_id_value(value)
    return str(value)


def validate_id_value(value: object) -> None:
    if isinstance(value, bool) or value is None or not isinstance(value, (int, str)):
        raise ValueError("id 必须是 int 或 str")
    if isinstance(value, str) and value == "":
        raise ValueError("id 不能为空字符串")


def validate_database(data: object) -> Database:
    if not isinstance(data, dict):
        raise DataValidationError("顶层 JSON 必须是 object")

    validated: Database = {}

    for resource_name, items in data.items():
        if not isinstance(resource_name, str):
            raise DataValidationError("资源名称必须是字符串")
        if not isinstance(items, list):
            raise DataValidationError(f"资源 {resource_name} 的值必须是数组")

        seen_ids: set[str] = set()
        validated_items = []

        for item in items:
            if not isinstance(item, dict):
                raise DataValidationError(f"资源 {resource_name} 的元素必须是 object")
            if "id" not in item:
                raise DataValidationError(f"资源 {resource_name} 中存在缺失 id 的记录")

            try:
                item_id = normalize_id(item["id"])
            except ValueError as exc:
                raise DataValidationError(f"资源 {resource_name} 中存在非法 id: {exc}") from exc

            if item_id in seen_ids:
                raise DataValidationError(f"资源 {resource_name} 中存在重复 id: {item['id']}")

            seen_ids.add(item_id)
            validated_items.append(dict(item))

        validated[resource_name] = validated_items

    return validated
