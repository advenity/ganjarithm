from ganjarithm.core.storage.base import StorageBackend
from ganjarithm.core.storage.registry import StorageBackendRegistry

class StorageManager:

    def __init__(self, backend: StorageBackend):
        if not isinstance(backend, StorageBackend):
            raise TypeError(
                "backend must implement StorageBackend."
            )

        self.backend = backend

    def save(self, experiment, path):
        return self.backend.save(experiment, path)

    def load(self, path):
        return self.backend.load(path)

    def set_backend(self, backend: StorageBackend):
        if not isinstance(backend, StorageBackend):
            raise TypeError(
                "backend must implement StorageBackend."
            )

        self.backend = backend

    @classmethod
    def from_backend(cls, name: str):
        backend_class = StorageBackendRegistry.get(name)
        backend = backend_class()

        return cls(backend)
