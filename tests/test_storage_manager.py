
import pytest

from ganjarithm.core.experiment import Experiment
from ganjarithm.core.storage import JSONStorage, StorageManager


def test_storage_manager_save_and_load(tmp_path):
    experiment = Experiment("iris-classification")
    experiment.set_parameter("epochs", 100)
    experiment.log_metric("accuracy", 0.94)

    storage = StorageManager(JSONStorage())
    path = tmp_path / "iris.json"

    storage.save(experiment, path)
    loaded = storage.load(path)

    assert loaded.id == experiment.id
    assert loaded.name == experiment.name
    assert loaded.parameters == experiment.parameters
    assert loaded.metrics == experiment.metrics


def test_storage_manager_rejects_invalid_backend():
    with pytest.raises(TypeError):
        StorageManager(object())