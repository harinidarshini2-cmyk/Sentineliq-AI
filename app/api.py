from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.detector import ThreatDetector, ModelNotTrainedError
from app.investigator import InvestigationWorkflow

app = FastAPI(
    title="SentinelIQ API",
    description="Defensive ML threat detection and investigation demo API",
    version="0.1.0"
)
detector = ThreatDetector()
workflow = InvestigationWorkflow()

class NetworkEvent(BaseModel):
    duration: float = Field(ge=0, le=1e9)
    src_bytes: float = Field(ge=0, le=1e12)
    dst_bytes: float = Field(ge=0, le=1e12)
    packet_count: float = Field(ge=0, le=1e9)
    failed_logins: float = Field(ge=0, le=1e6)
    unique_dst_ports: float = Field(ge=0, le=65535)
    connection_rate: float = Field(ge=0, le=1e9)
    protocol: str = "tcp"
    service: str = "unknown"

@app.get("/health")
def health():
    return {"status": "ok", "model_ready": detector.ready(), "service": "SentinelIQ"}

@app.post("/analyze")
def analyze(event: NetworkEvent):
    payload = event.model_dump()
    try:
        result = detector.analyze(payload)
    except ModelNotTrainedError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    investigation = workflow.run(payload, result)
    return {"event": payload, "detection": result, "investigation": investigation}
