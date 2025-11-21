from rapidfuzz import fuzz
from typing import List, Dict
from ..models import AppMetadata, EvidenceItem

KNOWN_LEGIT_PACKAGES = {
    "whatsapp": "com.whatsapp",
    "facebook": "com.facebook.katana",
    "instagram": "com.instagram.android",
    "telegram": "org.telegram.messenger",
    "spotify": "com.spotify.music",
    "netflix": "com.netflix.mediaclient"
}

class MetadataAnalyzer:
    def analyze(self, app: AppMetadata) -> List[EvidenceItem]:
        evidence = []
        
        # Check for typosquatting against known brands
        app_name_lower = app.name.lower()
        for brand, legit_pkg in KNOWN_LEGIT_PACKAGES.items():
            if brand in app_name_lower and app.package_id != legit_pkg:
                # Calculate similarity
                similarity = fuzz.ratio(app.package_id, legit_pkg)
                if similarity > 80:
                    evidence.append(EvidenceItem(
                        signal_type="Typosquatting",
                        description=f"Package ID '{app.package_id}' is very similar to legitimate '{legit_pkg}' for brand '{brand}'",
                        confidence=95.0
                    ))
                elif similarity > 60:
                    evidence.append(EvidenceItem(
                        signal_type="Typosquatting",
                        description=f"Package ID '{app.package_id}' resembles legitimate '{legit_pkg}'",
                        confidence=70.0
                    ))
        
        # Check for suspicious package ID patterns
        if "com.example" in app.package_id or "test" in app.package_id.split('.'):
             evidence.append(EvidenceItem(
                signal_type="Suspicious Package ID",
                description=f"Package ID '{app.package_id}' contains generic or test segments",
                confidence=60.0
            ))
            
        return evidence
