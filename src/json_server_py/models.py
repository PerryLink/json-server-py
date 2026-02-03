from typing import Any

JsonPrimitive = str | int | float | bool | None
JsonValue = JsonPrimitive | dict[str, Any] | list[Any]
Record = dict[str, Any]
Database = dict[str, list[Record]]
