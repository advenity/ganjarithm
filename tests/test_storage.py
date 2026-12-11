
import pytest

from ganjarithm.core.experiment import Experiment
from ganjarithm.core.storage.json import JSONStorage
from ganjarithm.core.storage.base import StorageBackend
from ganjarithm.core.exceptions import StorageError

def test_json_storage_round_trip(tmp_path):
    experiment = Experiment("iris-classification")
    experiment.set_parameter("learning_rate", 0.01)
    experiment.log_metric("accuracy", 0.94)

    storage = JSONStorage()
    path = tmp_path / "iris.json"

    storage.save(experiment, path)
    loaded = storage.load(path)

    assert loaded.id == experiment.id
    assert loaded.name == experiment.name
    assert loaded.parameters == experiment.parameters
    assert loaded.metrics == experiment.metrics
    assert loaded.created_at == experiment.created_at


def test_storage_backend_cannot_be_instantiated():
    with pytest.raises(TypeError):
        StorageBackend()


def test_json_storage_preserves_existing_file_on_failure(tmp_path, monkeypatch):
    import json

    experiment = Experiment("iris-classification")
    storage = JSONStorage()

    path = tmp_path / "iris.json"
    storage.save(experiment, path)

    original_content = path.read_text(encoding="utf-8")

    def failing_dump(*args, **kwargs):
        raise OSError("Simulated write failure")

    monkeypatch.setattr(json, "dump", failing_dump)

    with pytest.raises(StorageError, match="Simulated write failure"):
        storage.save(experiment, path)

    assert path.read_text(encoding="utf-8") == original_content


def test_json_storage_raises_not_found_error(tmp_path):
    from ganjarithm.core.exceptions import StorageNotFoundError

    storage = JSONStorage()

    with pytest.raises(StorageNotFoundError, match="not found"):
        storage.load(tmp_path / "missing.json")


def test_json_storage_raises_corruption_error(tmp_path):
    from ganjarithm.core.exceptions import StorageCorruptionError

    path = tmp_path / "corrupt.json"
    path.write_text('{"name": "broken"', encoding="utf-8")

    with pytest.raises(StorageCorruptionError, match="invalid"):
        JSONStorage().load(path)


def test_json_storage_raises_corruption_error_for_invalid_experiment(tmp_path):
    from ganjarithm.core.exceptions import StorageCorruptionError

    path = tmp_path / "invalid.json"
    path.write_text('{"name": "broken"}', encoding="utf-8")

    with pytest.raises(StorageCorruptionError, match="invalid"):
        JSONStorage().load(path)


def test_json_storage_wraps_save_os_errors(tmp_path, monkeypatch):
    from ganjarithm.core.exceptions import StorageError

    storage = JSONStorage()
    experiment = Experiment("iris-classification")

    def failing_mkdir(*args, **kwargs):
        raise OSError("Simulated filesystem failure")

    monkeypatch.setattr(
        "pathlib.Path.mkdir",
        failing_mkdir
    )

    with pytest.raises(StorageError, match="Simulated filesystem failure"):
        storage.save(experiment, tmp_path / "experiments" / "iris.json")
