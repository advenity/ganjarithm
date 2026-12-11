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

        normalized_name = name.strip().lower()

        if normalized_name in cls._backends:
            raise ValueError(
                f"Storage backend '{normalized_name}' is already registered."
            )

        cls._backends[normalized_name] = backend


    @classmethod
    def get(cls, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Backend name must be a non-empty string.")

        normalized_name = name.strip().lower()

        try:
            return cls._backends[normalized_name]
        except KeyError:
            raise ValueError(
                f"Storage backend '{normalized_name}' is not registered."
            ) from None

    @classmethod
    def available(cls):
        return list(cls._backends.keys())

    @classmethod
    def clear(cls):
        cls._backends.clear()

    @classmethod
    def unregister(cls, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Backend name must be a non-empty string.")

        normalized_name = name.strip().lower()

        if normalized_name not in cls._backends:
            raise ValueError(
                f"Storage backend '{normalized_name}' is not registered."
            )

        del cls._backends[normalized_name]