from typing import List, Optional, Dict
from pydantic import BaseModel, Field

class Review(BaseModel):
    author: str
    rating: int
    content: str
    date: str

class AppMetadata(BaseModel):
    name: str
    package_id: str
    publisher: str
    description: str
    version: str
    icon_url: Optional[str] = None
    screenshots: List[str] = []
    reviews: List[Review] = []
    permissions: List[str] = []
    certificate_fingerprint: Optional[str] = None
    
class EvidenceItem(BaseModel):
    signal_type: str
    description: str
    confidence: float

class AnalysisResult(BaseModel):
    classification: str = Field(..., description="Likely Fake / Suspicious / Likely Legitimate")
    confidence_score: float = Field(..., ge=0, le=100)
    key_evidence: List[EvidenceItem]
    risk_analysis: str
    recommended_actions: List[str]
