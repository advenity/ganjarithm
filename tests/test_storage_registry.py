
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