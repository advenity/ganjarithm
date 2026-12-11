
import pytest

from ganjarithm.core.experiment import Experiment
from ganjarithm.core.storage.json import JSONStorage
from ganjarithm.core.storage.base import StorageBackend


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