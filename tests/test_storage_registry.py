
import pytest

from ganjarithm.core.storage.base import StorageBackend
from ganjarithm.core.storage.json import JSONStorage
from ganjarithm.core.storage.registry import StorageBackendRegistry

def test_registry_registers_backend():
    StorageBackendRegistry.register("json_test", JSONStorage)

    assert StorageBackendRegistry.get("json_test") is JSONStorage

def test_registry_normalizes_backend_name():
    StorageBackendRegistry.register("json_upper_test", JSONStorage)

    assert StorageBackendRegistry.get("JSON_UPPER_TEST") is JSONStorage

def test_registry_lists_available_backends():
    StorageBackendRegistry.register("json_list_test", JSONStorage)

    assert "json_list_test" in StorageBackendRegistry.available()

def test_registry_rejects_invalid_backend():
    with pytest.raises(TypeError, match="inherit from StorageBackend"):
        StorageBackendRegistry.register("invalid", dict)

def test_registry_rejects_unknown_backend():
    with pytest.raises(ValueError, match="not registered"):
        StorageBackendRegistry.get("unknown_backend_test")

def test_registry_rejects_empty_name():
    with pytest.raises(ValueError, match="non-empty string"):
        StorageBackendRegistry.register("", JSONStorage)

def test_registry_supports_custom_backend():
    class CustomStorage(StorageBackend):

        def save(self, experiment, path):
            pass

        def load(self, path):
            pass

    StorageBackendRegistry.register("custom_test", CustomStorage)

    backend_class = StorageBackendRegistry.get("custom_test")

    assert backend_class is CustomStorage

def test_registry_rejects_duplicate_backend():
    StorageBackendRegistry.register("duplicate_test", JSONStorage)

    with pytest.raises(ValueError, match="already registered"):
        StorageBackendRegistry.register("duplicate_test", JSONStorage)

def test_registry_normalizes_whitespace_in_backend_name():
    StorageBackendRegistry.register(" whitespace_test ", JSONStorage)

    assert StorageBackendRegistry.get("whitespace_test") is JSONStorage

def test_registry_clear_removes_all_backends():
    StorageBackendRegistry.register("clear_test", JSONStorage)

    StorageBackendRegistry.clear()

    assert StorageBackendRegistry.available() == []

    StorageBackendRegistry.register("json", JSONStorage)

def test_registry_get_normalizes_whitespace():
    StorageBackendRegistry.register("get_whitespace_test", JSONStorage)

    assert (
        StorageBackendRegistry.get("  GET_WHITESPACE_TEST  ")
        is JSONStorage
    )

def test_registry_get_rejects_invalid_name():
    with pytest.raises(ValueError, match="non-empty string"):
        StorageBackendRegistry.get(None)

def test_registry_unregisters_backend():
    StorageBackendRegistry.register("unregister_test", JSONStorage)

    StorageBackendRegistry.unregister("unregister_test")

    assert "unregister_test" not in StorageBackendRegistry.available()

def test_registry_unregister_normalizes_name():
    StorageBackendRegistry.register("unregister_upper_test", JSONStorage)

    StorageBackendRegistry.unregister("  UNREGISTER_UPPER_TEST  ")

    assert "unregister_upper_test" not in StorageBackendRegistry.available()


def test_registry_unregister_rejects_unknown_backend():
    with pytest.raises(ValueError, match="not registered"):
        StorageBackendRegistry.unregister("unknown_unregister_test")
