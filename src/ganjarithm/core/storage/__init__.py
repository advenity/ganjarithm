from ganjarithm.core.storage.base import StorageBackend
from ganjarithm.core.storage.json import JSONStorage
from ganjarithm.core.storage.manager import StorageManager
from ganjarithm.core.storage.registry import StorageBackendRegistry

StorageBackendRegistry.register("json", JSONStorage)

__all__ = [
    "StorageBackend",
    "JSONStorage",
    "StorageManager",
    "StorageBackendRegistry",
]
