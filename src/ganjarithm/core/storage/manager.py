from ganjarithm.core.storage.base import StorageBackend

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