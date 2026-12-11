from uuid import uuid4
from datetime import datetime, timezone

class Experiment:
    def __init__(self, name):
        self.id = str(uuid4())
        self.name = name
        self.parameters = {}
        self.metrics = {}
        self.created_at = datetime.now(timezone.utc)

    def set_parameter(self, key, value):
        self.parameters[key] = value

    def log_metric(self, key, value):
        self.metrics[key] = value

    def get_info(self):
        return {
            "id": self.id,
            "name": self.name,
            "parameters": self.parameters,
            "metrics": self.metrics,
            "created_at": self.created_at.isoformat()
        }
    
    @classmethod
    def from_info(cls, data):
        experiment = cls(data["name"])

        experiment.id = data["id"]
        experiment.parameters = data["parameters"]
        experiment.metrics = data["metrics"]
        experiment.created_at = datetime.fromisoformat(
            data["created_at"]
        )

        return experiment
