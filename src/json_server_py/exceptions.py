class JsonServerPyError(Exception):
    pass


class StorageError(JsonServerPyError):
    pass


class DataValidationError(StorageError):
    pass


class ResourceNotFoundError(StorageError):
    pass


class ItemNotFoundError(StorageError):
    pass


class ConflictError(StorageError):
    pass


class PersistenceError(StorageError):
    pass
