import json
import os
import tempfile

from pathlib import Path

from ganjarithm.core.experiment import Experiment
from ganjarithm.core.storage.base import StorageBackend

from ganjarithm.core.exceptions import (
    StorageNotFoundError,
    StorageCorruptionError,
    StorageError,
)

class JSONStorage(StorageBackend):

    def save(self, experiment, path):
        path = Path(path)
        temporary_path = None

        try:
            path.parent.mkdir(parents=True, exist_ok=True)

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=path.parent,
                delete=False,
                suffix=".tmp"
            ) as file:
                temporary_path = Path(file.name)

                json.dump(
                    experiment.get_info(),
                    file,
                    indent=4,
                    ensure_ascii=False
                )

                file.flush()
                os.fsync(file.fileno())

            os.replace(temporary_path, path)

        except OSError as error:
            raise StorageError(
                f"Unable to save experiment to: {path}. "
                f"Reason: {error}"
            ) from error

        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)

    def load(self, path):
        path = Path(path)

        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            return Experiment.from_info(data)

        except FileNotFoundError as error:
            raise StorageNotFoundError(
                f"Experiment file not found: {path}"
            ) from error

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise StorageCorruptionError(
                f"Unable to load experiment: {path}. "
                f"Stored data is invalid: {error}"
            ) from error

        except OSError as error:
            raise StorageError(
                f"Unable to access experiment file: {path}. "
                f"Reason: {error}"
            ) from error