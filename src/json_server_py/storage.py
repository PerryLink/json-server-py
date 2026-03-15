from copy import deepcopy
from pathlib import Path

from json_server_py.models import Database, Record
from json_server_py.utils.json_io import read_json_file, write_json_file
from json_server_py.utils.validators import validate_database


class JSONStorage:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._data: Database = {}

    def load(self) -> None:
        raw_data = read_json_file(self.db_path)
        self._data = validate_database(raw_data)

    def save(self) -> None:
        write_json_file(self.db_path, self._data)

    def list_resources(self) -> list[str]:
        return list(self._data.keys())

    def has_resource(self, resource: str) -> bool:
        return resource in self._data

    def get_collection(self, resource: str) -> list[Record]:
        return self._data[resource]

    def snapshot_collection(self, resource: str) -> list[Record]:
        return deepcopy(self.get_collection(resource))
