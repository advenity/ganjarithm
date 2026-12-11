class GanjarithmError(Exception):
    """Base exception for all Ganjarithm errors."""

class StorageError(GanjarithmError):
    """Base exception for storage-related errors."""

class StorageNotFoundError(StorageError):
    """Raised when a requested storage resource does not exist."""

class StorageCorruptionError(StorageError):
    """Raised when stored data cannot be read or reconstructed."""

class ExperimentError(GanjarithmError):
    """Base exception for experiment-related errors."""