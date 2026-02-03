from collections.abc import Callable
from functools import wraps
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Response, status

from json_server_py import __version__
from json_server_py.exceptions import ConflictError, ItemNotFoundError, ResourceNotFoundError
from json_server_py.services.data_service import DataService
from json_server_py.services.resource_service import ResourceService
from json_server_py.storage import JSONStorage


def create_resource_router(storage: JSONStorage) -> APIRouter:
    router = APIRouter()
    resource_service = ResourceService(storage)
    data_service = DataService(storage)

    @router.get("/")
    def root() -> dict[str, Any]:
        return {
            "name": "json-server-py",
            "version": __version__,
            "resources": resource_service.list_resources(),
        }

    @router.get("/_health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    for resource in resource_service.list_resources():
        register_resource_routes(router, resource, data_service)

    return router


def _http_error(exc: Exception) -> HTTPException:
    if isinstance(exc, (ResourceNotFoundError, ItemNotFoundError)):
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    if isinstance(exc, ConflictError):
        return HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc))
    if isinstance(exc, ValueError):
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    raise exc


def _handle_service_errors(handler: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(handler)
    def wrapped(*args: Any, **kwargs: Any) -> Any:
        try:
            return handler(*args, **kwargs)
        except (ResourceNotFoundError, ItemNotFoundError, ConflictError, ValueError) as exc:
            raise _http_error(exc) from exc

    return wrapped


def register_resource_routes(router: APIRouter, resource: str, data_service: DataService) -> None:
    @_handle_service_errors
    def list_items(
        _sort: str | None = Query(default=None),
        _order: str = Query(default="asc"),
        _limit: int | None = Query(default=None),
        _page: int | None = Query(default=None),
        title: str | None = Query(default=None),
        name: str | None = Query(default=None),
        content: str | None = Query(default=None),
        id: str | None = Query(default=None),
    ) -> list[dict[str, Any]]:
        filters = {
            key: value
            for key, value in {
                "title": title,
                "name": name,
                "content": content,
                "id": id,
            }.items()
            if value is not None
        }
        return data_service.list_items(
            resource,
            filters=filters,
            sort_by=_sort,
            order=_order,
            limit=_limit,
            page=_page,
        )

    @_handle_service_errors
    def get_item(item_id: str) -> dict[str, Any]:
        return data_service.get_item(resource, item_id)

    @_handle_service_errors
    def create_item(payload: dict[str, Any]) -> dict[str, Any]:
        return data_service.create_item(resource, payload)

    @_handle_service_errors
    def update_item(item_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        return data_service.update_item(resource, item_id, payload)

    @_handle_service_errors
    def patch_item(item_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        return data_service.patch_item(resource, item_id, payload)

    @_handle_service_errors
    def delete_item(item_id: str) -> Response:
        data_service.delete_item(resource, item_id)
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    router.add_api_route(f"/{resource}", list_items, methods=["GET"], tags=[resource])
    router.add_api_route(f"/{resource}/{{item_id}}", get_item, methods=["GET"], tags=[resource])
    router.add_api_route(f"/{resource}", create_item, methods=["POST"], tags=[resource], status_code=status.HTTP_201_CREATED)
    router.add_api_route(f"/{resource}/{{item_id}}", update_item, methods=["PUT"], tags=[resource])
    router.add_api_route(f"/{resource}/{{item_id}}", patch_item, methods=["PATCH"], tags=[resource])
    router.add_api_route(f"/{resource}/{{item_id}}", delete_item, methods=["DELETE"], tags=[resource])
