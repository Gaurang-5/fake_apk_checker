import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import json
from src.models import AppMetadata, Review
from src.engine import RiskEngine

st.set_page_config(page_title="App Fraud Detector", layout="wide")

st.title("📱 Mobile App Anti-Fraud Intelligence")
st.markdown("Enter app details below to detect potential fakes, clones, or malware.")

with st.form("app_analysis_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("App Name", placeholder="e.g. WhatsApp Messenger")
        package_id = st.text_input("Package / Bundle ID", placeholder="e.g. com.whatsapp")
        publisher = st.text_input("Publisher / Developer", placeholder="e.g. WhatsApp LLC")
        version = st.text_input("Version", placeholder="e.g. 2.24.1.1")
        
    with col2:
        description = st.text_area("App Description", placeholder="Paste store description here...", height=100)
        icon_url = st.text_input("Icon URL (Optional)")
        cert_fingerprint = st.text_input("Certificate Fingerprint (Optional)", placeholder="SHA1: ...")
    
    st.subheader("Reviews (Optional)")
    reviews_input = st.text_area("Paste reviews (one per line) or leave empty", height=100)
    
    submitted = st.form_submit_button("Analyze App")

if submitted:
    # Construct AppMetadata
    reviews = []
    if reviews_input:
        for line in reviews_input.split('\n'):
            if line.strip():
                reviews.append(Review(author="Anonymous", rating=0, content=line.strip(), date="2024-01-01"))
    
    app_data = AppMetadata(
        name=name,
        package_id=package_id,
        publisher=publisher,
        description=description,
        version=version,
        icon_url=icon_url if icon_url else None,
        certificate_fingerprint=cert_fingerprint if cert_fingerprint else None,
        reviews=reviews
    )
    
    # Run Analysis
    engine = RiskEngine()
    with st.spinner("Analyzing signals..."):
        result = engine.analyze(app_data)
    
    # Display Results
    st.divider()
    
    # Header with Classification
    color = "green"
    if result.classification == "Likely Fake":
        color = "red"
    elif result.classification == "Suspicious":
        color = "orange"
        
    st.markdown(f"<h2 style='color:{color}'>{result.classification}</h2>", unsafe_allow_html=True)
    st.metric("Confidence Score", f"{result.confidence_score:.1f}%")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("🛡️ Risk Analysis")
        st.info(result.risk_analysis)
        
        st.subheader("📋 Recommended Actions")
        for action in result.recommended_actions:
            st.write(f"- {action}")
            
    with col_right:
        st.subheader("🔍 Key Evidence")
        if result.key_evidence:
            for item in result.key_evidence:
                st.warning(f"**{item.signal_type}** ({item.confidence}%)\n\n{item.description}")
        else:
            st.success("No negative signals detected.")
            
    # Raw JSON expander
    with st.expander("View Raw Analysis JSON"):
        st.json(result.model_dump())
