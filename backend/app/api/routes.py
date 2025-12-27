"""API routes for MLOps"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any, Dict
from app.mlops.experiment import tracker

router = APIRouter()

class ExperimentRequest(BaseModel):
    name: str
    parameters: Dict[str, Any]
    tags: Dict[str, str] = None

@router.post("/experiments")
async def create_experiment(request: ExperimentRequest):
    try:
        return await tracker.create_experiment(request.name, request.parameters, request.tags)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/experiments")
async def list_experiments():
    try:
        return await tracker.list_experiments()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


