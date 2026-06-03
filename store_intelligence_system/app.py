from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from pipeline import CCTVProcessingPipeline
from config import settings

app = FastAPI(title="Store Intelligence Real-Time System API", version="1.0.0")

# Enable CORS for frontend dashboard connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Active WebSocket connections tracker
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()
pipeline = CCTVProcessingPipeline(camera_id="cam_main_entrance_01")


@app.get("/")
def read_root():
    """
    Root Endpoint: Fixed the 404 error by providing a landing guide 
    for the Store Intelligence System.
    """
    return {
        "message": "Welcome to the Store Intelligence System API!",
        "documentation": "Visit /docs for the interactive API schema.",
        "realtime_stream": "Connect via WebSocket to /ws/live-metrics"
    }


@app.get("/health")
def health_check():
    """Health check endpoint for production monitoring."""
    return {"status": "healthy", "pipeline_active": True}


@app.websocket("/ws/live-metrics")
async def websocket_endpoint(websocket: WebSocket):
    """
    Real-Time WebSocket Stream: Ingests simulated frame data, 
    processes it through the AI pipeline, detects anomalies, and pushes updates.
    """
    await manager.connect(websocket)
    try:
        while True:
            # Simulate real-time stream ingestion and analysis loop
            event_data = pipeline.simulate_inference()
            anomaly = pipeline.detect_anomalies(event_data)
            
            payload = {
                "event": event_data.model_dump(),
                "alert": anomaly.model_dump() if anomaly else None
            }
            
            await websocket.send_json(payload)
            await asyncio.sleep(1)  # Simulating 1 FPS frame ingestion rate
    except WebSocketDisconnect:
        manager.disconnect(websocket)