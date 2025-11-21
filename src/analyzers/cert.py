from typing import List
from ..models import AppMetadata, EvidenceItem

DEBUG_CERT_FINGERPRINT = "SHA1: 5E:8F:16:06:2E:A3:CD:2C:4A:0D:54:78:76:BA:A6:F3:8C:AB:CD:90" # Example debug key

class CertAnalyzer:
    def analyze(self, app: AppMetadata) -> List[EvidenceItem]:
        evidence = []
        
        if not app.certificate_fingerprint:
            return evidence
            
        if app.certificate_fingerprint == DEBUG_CERT_FINGERPRINT:
            evidence.append(EvidenceItem(
                signal_type="Insecure Certificate",
                description="App signed with a debug certificate (not for production)",
                confidence=100.0
            ))
            
        return evidence
