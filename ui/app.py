# ui/app.py
import sys
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT_DIR)
import streamlit as st
from agent.pipeline import CreativePipeline

st.title("Open‑Source Creative Agentic Moodboard Generator")

pipeline = CreativePipeline()

prompt = st.text_input("Describe your creative idea:")

if st.button("Generate"):
    with st.spinner("Generating..."):
        result = pipeline.run(prompt)

    st.subheader("Concepts")
    st.write(result["concepts"])

    st.subheader("References")
    st.write(result["references"])

    st.subheader("Generated Images")
    for img in result["images"]:
        st.image(img)

    st.subheader("Moodboard")
    st.image(result["moodboard"])

    st.subheader("Evaluation Score")
    st.write(result["score"])