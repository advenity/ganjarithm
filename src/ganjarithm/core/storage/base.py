from abc import ABC, abstractmethod

class StorageBackend(ABC):

    @abstractmethod
    def save(self, experiment, path):
        """Save an experiment to storage."""
        pass

    @abstractmethod
    def load(self, path):
        """Load an experiment from storage."""
        pass
