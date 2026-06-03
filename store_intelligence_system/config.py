import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Kafka Configurations
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    KAFKA_TOPIC_EVENTS: str = "store-cctv-events"
    KAFKA_TOPIC_ANOMALIES: str = "store-anomalies"

    # AI Pipeline Mock / Config
    MODEL_CONFIDENCE_THRESHOLD: float = 0.65
    FRAME_PROCESSING_INTERVAL: int = 5  # Process every Nth frame to save compute

    # Server Config
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    class Config:
        env_file = ".env"

settings = Settings()