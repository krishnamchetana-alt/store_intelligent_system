import json
import time
import random
from datetime import datetime
from typing import Optional  # <--- ADD THIS LINE HERE!

from schema import FrameEvent, TrackedObject, BoundingBox, AnomalyAlert
from config import settings

class CCTVProcessingPipeline:
    def __init__(self, camera_id: str):
        self.camera_id = camera_id
        self.frame_counter = 0

    def simulate_inference(self) -> FrameEvent:
        """Simulates AI model inference (e.g., YOLOv8 + ByteTrack) on a frame."""
        self.frame_counter += 1
        num_objects = random.randint(2, 8)
        detections = []
        dwell_times = {}

        for i in range(num_objects):
            obj_id = f"cust_{100 + i}"
            detections.append(TrackedObject(
                object_id=obj_id,
                label="customer",
                confidence=round(random.uniform(0.7, 0.99), 2),
                bbox=BoundingBox(x_min=10.0, y_min=20.0, x_max=50.0, y_max=60.0)
            ))
            dwell_times[obj_id] = round(random.uniform(5.5, 120.0), 1)

        return FrameEvent(
            camera_id=self.camera_id,
            frame_id=self.frame_counter,
            detections=detections,
            customer_count=len(detections),
            dwell_times=dwell_times
        )

    def detect_anomalies(self, event: FrameEvent) -> Optional[AnomalyAlert]:
        """Real-time complex event processing (CEP) rule engine for anomalies."""
        # Rule 1: Crowding Threshold
        if event.customer_count > 6:
            return AnomalyAlert(
                alert_id=f"alert_{int(time.time())}",
                camera_id=self.camera_id,
                anomaly_type="crowding",
                description=f"High density detected: {event.customer_count} people in zone.",
                severity="MEDIUM"
            )
        
        # Rule 2: Suspicious Loitering
        for obj_id, duration in event.dwell_times.items():
            if duration > 100.0:
                return AnomalyAlert(
                    alert_id=f"alert_{int(time.time())}",
                    camera_id=self.camera_id,
                    anomaly_type="loitering",
                    description=f"Object {obj_id} has been stationary for over 100 seconds.",
                    severity="HIGH"
                )
        return None