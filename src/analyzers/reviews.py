from collections import Counter
from typing import List
from ..models import AppMetadata, EvidenceItem

class ReviewAnalyzer:
    def analyze(self, app: AppMetadata) -> List[EvidenceItem]:
        evidence = []
        reviews = app.reviews
        
        if not reviews:
            return evidence
            
        # Check for repetitive content
        contents = [r.content.lower().strip() for r in reviews]
        total_reviews = len(reviews)
        
        # Count duplicates
        counts = Counter(contents)
        most_common = counts.most_common(3)
        
        for content, count in most_common:
            if count > 1 and (count / total_reviews) > 0.3: # More than 30% are identical
                 evidence.append(EvidenceItem(
                    signal_type="Review Fraud",
                    description=f"Suspicious repetition: '{content[:30]}...' appears in {count}/{total_reviews} reviews",
                    confidence=85.0
                ))
        
        # Check for rating distribution (all 5 stars with short text is suspicious)
        five_star_short = [r for r in reviews if r.rating == 5 and len(r.content.split()) < 5]
        if len(five_star_short) / total_reviews > 0.5:
             evidence.append(EvidenceItem(
                signal_type="Review Fraud",
                description="High volume of short 5-star reviews",
                confidence=60.0
            ))
            
        return evidence
