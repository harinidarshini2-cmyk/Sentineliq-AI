import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="SentinelIQ", page_icon="🛡️", layout="wide")
st.title("🛡️ SentinelIQ")
st.caption("ML-powered cyber threat detection and investigation | Educational MVP")
st.warning("Demo system: predictions are not proof of an attack. Always validate with authorized security logs and human review.")

with st.sidebar:
    st.header("Network event")
    sample = st.button("Use sample event")
    if sample:
        st.session_state.update({
            "duration": 120.0, "src_bytes": 95000.0, "dst_bytes": 1200.0,
            "packet_count": 1800.0, "failed_logins": 8.0,
            "unique_dst_ports": 24.0, "connection_rate": 75.5
        })
    duration = st.number_input("Duration", min_value=0.0, value=float(st.session_state.get("duration", 20.0)))
    src_bytes = st.number_input("Source bytes", min_value=0.0, value=float(st.session_state.get("src_bytes", 1500.0)))
    dst_bytes = st.number_input("Destination bytes", min_value=0.0, value=float(st.session_state.get("dst_bytes", 2000.0)))
    packet_count = st.number_input("Packet count", min_value=0.0, value=float(st.session_state.get("packet_count", 80.0)))
    failed_logins = st.number_input("Failed logins", min_value=0.0, value=float(st.session_state.get("failed_logins", 0.0)))
    unique_dst_ports = st.number_input("Unique destination ports", min_value=0.0, value=float(st.session_state.get("unique_dst_ports", 3.0)))
    connection_rate = st.number_input("Connection rate", min_value=0.0, value=float(st.session_state.get("connection_rate", 3.0)))
    protocol = st.selectbox("Protocol", ["tcp", "udp", "icmp"])
    service = st.text_input("Service", "unknown")
    analyze = st.button("Analyze event", type="primary", use_container_width=True)

try:
    health = requests.get(f"{API_URL}/health", timeout=3).json()
    st.caption(f"API status: {health['status']} · Models ready: {health['model_ready']}")
except requests.RequestException:
    st.error("Cannot connect to the API. Start it first with: python run_api.py")
    st.stop()

if analyze:
    payload = {
        "duration": duration, "src_bytes": src_bytes, "dst_bytes": dst_bytes,
        "packet_count": packet_count, "failed_logins": failed_logins,
        "unique_dst_ports": unique_dst_ports, "connection_rate": connection_rate,
        "protocol": protocol, "service": service
    }
    with st.spinner("Running ML detection and investigation workflow..."):
        try:
            response = requests.post(f"{API_URL}/analyze", json=payload, timeout=60)
            response.raise_for_status()
            result = response.json()
            detection = result["detection"]
            investigation = result["investigation"]
            c1, c2, c3 = st.columns(3)
            c1.metric("Prediction", detection["prediction"])
            c2.metric("Risk score", f"{detection['risk_score']}/100")
            c3.metric("Severity", detection["severity"])
            st.subheader("Model signals")
            st.progress(float(detection["threat_probability"]), text=f"Threat probability: {detection['threat_probability']:.1%}")
            st.write(f"Anomaly score: **{detection['anomaly_score']:.3f}**")
            st.caption(f"Model version: {detection['model_version']}")
            st.subheader("AI investigation")
            st.write(investigation["explanation"])
            st.subheader("Defensive recommendations")
            for item in investigation["recommendations"]:
                st.markdown(f"- {item}")
            st.subheader("Retrieved knowledge")
            if investigation["evidence"]:
                for item in investigation["evidence"]:
                    with st.expander(f"Reference match · score {item['score']}"):
                        st.write(item["text"])
            else:
                st.info("No strong text match in the local starter knowledge base.")
            st.info("Human analyst review required. No automatic blocking or containment is performed.")
            with st.expander("Raw JSON response"):
                st.json(result)
        except requests.RequestException as exc:
            st.error(f"Analysis failed: {exc}")
