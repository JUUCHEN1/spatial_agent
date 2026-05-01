from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class Severity(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class DetectedAnomaly(BaseModel):
    description: str = Field(..., description="Natural language description of the anomaly.")
    location: str = Field(..., description="Where the anomaly was found.")


class VisionAnalysis(BaseModel):
    detected_anomalies: List[DetectedAnomaly]


class SpatialIssue(BaseModel):
    issue_id: str
    description: str
    severity: Severity
    location: str
    suggested_action: str
