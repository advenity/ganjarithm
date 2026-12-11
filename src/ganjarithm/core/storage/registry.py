from ganjarithm.core.storage.base import StorageBackend

class StorageBackendRegistry:

    _backends = {}

    @classmethod
    def register(cls, name, backend):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Backend name must be a non-empty string.")

        if not isinstance(backend, type):
            raise TypeError("Backend must be a class.")

        if not issubclass(backend, StorageBackend):
            raise TypeError(
                "Backend must inherit from StorageBackend."
            )

        cls._backends[name.lower()] = backend

    @classmethod
    def get(cls, name):
        try:
            return cls._backends[name.lower()]
        except KeyError:
            raise ValueError(
                f"Storage backend '{name}' is not registered."
            )

    @classmethod
    def available(cls):
        return list(cls._backends.keys())
