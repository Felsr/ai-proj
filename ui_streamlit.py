# ui_streamlit.py
import streamlit as st
import requests
import json

st.title("AI Research Lab Simulator")
topic = st.text_input("Research topic", "AI in Disaster Management")
if st.button("Start Run"):
    with st.spinner("Running..."):
        resp = requests.post("http://localhost:8000/start", json={"topic": topic, "seed_docs": []})

        if resp.status_code == 200:
            data = resp.json()["result"]
            st.success(f"Completed — best score {data['best_score']:.3f}")
            st.subheader("Best draft")
            st.text(data["best_draft"]["content"])
            st.subheader("History")
            for h in data["history"]:
                st.write(f"Iteration {h['iteration']} — score {h['score']:.3f}")
                st.text(h["draft"]["content"][:800])
        else:
            st.error(f"API returned {resp.status_code}")

