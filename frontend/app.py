import streamlit as st
import requests

st.set_page_config(page_title="Title Verification", page_icon="✅", layout="centered")
st.title("Title Verification System")

with st.sidebar:
    st.header("API Settings")
    api_url = st.text_input("Backend URL", value="http://127.0.0.1:8000")
    timeout = st.number_input("Timeout (seconds)", min_value=1, max_value=30, value=10)

title = st.text_input("Enter your title", placeholder="e.g., Morning Herald")
submitted = st.button("Verify", type="primary")

if submitted:
    if not title.strip():
        st.error("Please enter a title before verifying.")
    else:
        try:
            with st.spinner("Checking title..."):
                res = requests.post(
                    f"{api_url.rstrip('/')}/verify",
                    json={"title": title.strip()},
                    timeout=timeout
                )
            res.raise_for_status()
            data = res.json()

            status = data.get("status", "UNKNOWN")
            reason = data.get("reason", "No reason provided")
            probability = data.get("probability", 0)

            if status.upper() in {"REJECTED", "DENIED"}:
                st.error(status)
            elif status.upper() in {"ACCEPTABLE", "ACCEPTED", "APPROVED"}:
                st.success(status)
            else:
                st.info(status)

            st.write("Reason:", reason)
            st.write("Verification Probability:", f"{probability}%")
        except requests.exceptions.RequestException as exc:
            st.error("Could not reach the backend. Is uvicorn running?")
            st.caption(f"Details: {exc}")