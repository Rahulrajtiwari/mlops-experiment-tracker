"""Experiment tracking with MLflow"""
import mlflow
from typing import Any, Dict
from loguru import logger
from app.config import settings

mlflow.set_tracking_uri(settings.MLFLOW_TRACKING_URI)

class ExperimentTracker:
    def __init__(self):
        self.client = mlflow.tracking.MlflowClient()
    
    async def create_experiment(self, name: str, parameters: Dict[str, Any], tags: Dict[str, str] = None) -> Dict[str, Any]:
        logger.info(f"Creating experiment: {name}")
        experiment = self.client.get_experiment_by_name(name)
        if experiment is None:
            experiment_id = self.client.create_experiment(name=name, tags=tags or {})
        else:
            experiment_id = experiment.experiment_id
        
        with mlflow.start_run(experiment_id=experiment_id) as run:
            for key, value in parameters.items():
                mlflow.log_param(key, value)
            if tags:
                for key, value in tags.items():
                    mlflow.set_tag(key, value)
            run_id = run.info.run_id
        
        return {"experiment_id": experiment_id, "run_id": run_id, "name": name, "parameters": parameters}
    
    async def list_experiments(self):
        experiments = self.client.search_experiments()
        return [{"experiment_id": exp.experiment_id, "name": exp.name, "lifecycle_stage": exp.lifecycle_stage} for exp in experiments]

tracker = ExperimentTracker()


