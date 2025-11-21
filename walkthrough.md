# Mobile App Anti-Fraud Intelligence - Verification Walkthrough

## Overview
We have built a system to detect fraudulent mobile apps by analyzing metadata, reviews, visual signals, and certificates.

## Verification Results

### Test Case 1: Fake WhatsApp Clone
**Input:** `data/fake_whatsapp.json`
- **Signals:**
    - Package ID: `com.whatsup.gold.messenger` (Typosquatting not triggered here as it's quite different, but could be if closer)
    - Reviews: Repetitive bot content ("Best app ever! Very fast.")
    - Icon: Hosted on suspicious domain
    - Certificate: Debug key
- **Result:**
    - **Classification:** Likely Fake
    - **Score:** 100.0
    - **Key Evidence:**
        - Review Fraud (Confidence: 85.0)
        - Visual Anomaly (Confidence: 80.0)
        - Insecure Certificate (Confidence: 100.0)

### Test Case 2: Legitimate WhatsApp
**Input:** `data/legit_whatsapp.json`
- **Signals:**
    - Package ID: `com.whatsapp`
    - Reviews: Organic
    - Certificate: Valid production key
- **Result:**
    - **Classification:** Likely Legitimate
    - **Score:** 0.0

## Usage
To run the analysis:
```bash
python3 -m src.main path/to/app_metadata.json
```

## GUI Preview
The application provides a Streamlit-based GUI for interactive analysis.

**Running the GUI:**
```bash
streamlit run src/gui.py
```

**Preview:**
![Streamlit App Screenshot](/Users/gaurangbhatia/.gemini/antigravity/brain/800d1345-bb53-446f-8c06-59a770ced210/streamlit_app_view_1763715901584.png)

**Interaction Recording:**
![App Interaction](/Users/gaurangbhatia/.gemini/antigravity/brain/800d1345-bb53-446f-8c06-59a770ced210/preview_app_1763715885277.webp)
