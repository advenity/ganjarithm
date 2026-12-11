import json
from pathlib import Path

from ganjarithm.core.storage.base import StorageBackend
from ganjarithm.core.experiment import Experiment

class JSONStorage(StorageBackend):

    def save(self, experiment, path):
        path = Path(path)

        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                experiment.get_info(),
                file,
                indent=4,
                ensure_ascii=False
            )

    def load(self, path):
        path = Path(path)

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return Experiment.from_info(data)