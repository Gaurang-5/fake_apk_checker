from typing import List
from ..models import AppMetadata, EvidenceItem

class VisualAnalyzer:
    def analyze(self, app: AppMetadata) -> List[EvidenceItem]:
        evidence = []
        
        # Placeholder for real image analysis
        # In a real system, we would download app.icon_url and compare perceptual hash
        
        if app.icon_url and "suspicious_hosting" in app.icon_url:
             evidence.append(EvidenceItem(
                signal_type="Visual Anomaly",
                description="Icon hosted on known suspicious domain",
                confidence=80.0
            ))
            
        return evidence
