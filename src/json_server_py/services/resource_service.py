from json_server_py.exceptions import ResourceNotFoundError
from json_server_py.storage import JSONStorage


class ResourceService:
    def __init__(self, storage: JSONStorage) -> None:
        self.storage = storage

    def list_resources(self) -> list[str]:
        return self.storage.list_resources()

    def ensure_resource_exists(self, resource: str) -> None:
        if not self.storage.has_resource(resource):
            raise ResourceNotFoundError(f"资源不存在: {resource}")
