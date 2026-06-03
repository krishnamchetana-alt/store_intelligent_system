from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class BoundingBox(BaseModel):
    x_min: float
    y_min: float
    x_max: float
    y_max: float

class TrackedObject(BaseModel):
    object_id: str
    label: str  # e.g., "customer", "staff", "product"
    confidence: float
    bbox: BoundingBox

class FrameEvent(BaseModel):
    camera_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    frame_id: int
    detections: List[TrackedObject]
    customer_count: int
    dwell_times: dict[str, float]  # object_id -> seconds spent in zone

class AnomalyAlert(BaseModel):
    alert_id: str
    camera_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    anomaly_type: str  # e.g., "loitering", "unauthorized_entry", "crowding"
    description: str
    severity: str  # LOW, MEDIUM, HIGH