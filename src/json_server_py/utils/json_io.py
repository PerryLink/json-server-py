import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any

from json_server_py.exceptions import PersistenceError, StorageError


def read_json_file(path: Path) -> Any:
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError as exc:
        raise StorageError("JSON 文件不存在") from exc
    except json.JSONDecodeError as exc:
        raise StorageError(f"JSON 解析失败: {exc.msg}") from exc
    except OSError as exc:
        raise StorageError(f"读取 JSON 文件失败: {exc}") from exc


def write_json_file(path: Path, data: Any) -> None:
    temp_path: str | None = None

    try:
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as file:
            temp_path = file.name
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.write("\n")

        os.replace(temp_path, path)
    except OSError as exc:
        if temp_path is not None:
            try:
                os.unlink(temp_path)
            except OSError:
                pass
        raise PersistenceError(f"写回 JSON 文件失败: {exc}") from exc
