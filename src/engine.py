from typing import List
from .models import AppMetadata, AnalysisResult, EvidenceItem
from .analyzers.metadata import MetadataAnalyzer
from .analyzers.reviews import ReviewAnalyzer
from .analyzers.visual import VisualAnalyzer
from .analyzers.cert import CertAnalyzer

class RiskEngine:
    def __init__(self):
        self.analyzers = [
            MetadataAnalyzer(),
            ReviewAnalyzer(),
            VisualAnalyzer(),
            CertAnalyzer()
        ]
        
    def analyze(self, app: AppMetadata) -> AnalysisResult:
        all_evidence: List[EvidenceItem] = []
        
        # Run all analyzers
        for analyzer in self.analyzers:
            all_evidence.extend(analyzer.analyze(app))
            
        # Calculate score
        if not all_evidence:
            score = 0.0
        else:
            # Simple weighted scoring: sum of confidences / number of signals (normalized)
            # Or just take the max confidence of the strongest signal
            # Let's do a max-based approach for safety: if we are 100% sure it's a fake, score is 100.
            max_conf = max(e.confidence for e in all_evidence)
            score = max_conf
            
        # Determine classification
        if score >= 90:
            classification = "Likely Fake"
            risk_level = "CRITICAL"
        elif score >= 50:
            classification = "Suspicious"
            risk_level = "HIGH"
        else:
            classification = "Likely Legitimate"
            risk_level = "LOW"
            
        # Risk Analysis Text
        if classification == "Likely Legitimate":
            risk_analysis = "No significant threats detected. App appears consistent with legitimate patterns."
            actions = ["Monitor for future changes"]
        else:
            risk_analysis = f"Detected {risk_level} risk indicators. Strongest signal: {all_evidence[0].signal_type if all_evidence else 'None'}."
            actions = ["Flag for manual review", "Deep dive on publisher history"]
            if score >= 90:
                actions.append("Initiate takedown request")
                
        return AnalysisResult(
            classification=classification,
            confidence_score=score,
            key_evidence=all_evidence,
            risk_analysis=risk_analysis,
            recommended_actions=actions
        )
