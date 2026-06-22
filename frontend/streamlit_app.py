import streamlit as st
import requests
import os

API_URL = "http://127.0.0.1:8000/generate_srs"

st.set_page_config(page_title="AI SRS Generator", layout="wide")

st.title("🚀 AI SRS Generator")

idea = st.text_area("Enter your project idea")

if st.button("Generate SRS"):

    if not idea:
        st.warning("Please enter a project idea")

    else:

        with st.spinner("Generating SRS..."):

            response = requests.post(
                API_URL,
                json={"idea": idea}
            )

        if response.status_code == 200:

            data = response.json()

            st.success("SRS Generated Successfully!")

            st.subheader("📌 Requirements")
            st.write(data["requirements"])

            st.subheader("👥 Actors")
            st.write(data["actors"])

            st.subheader("📊 Code for Diagrams (PlantUML)")
            st.code(data["uml"], language="text")

            st.subheader("📄 Structured SRS")
            st.json(data["srs"])

            st.subheader("⬇ Downloads")

            if os.path.exists(data["docx_path"]):
                with open(data["docx_path"], "rb") as file:
                    st.download_button(
                        label="📄 Download DOCX",
                        data=file,
                        file_name="SRS.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )

        else:
            st.error("Failed to generate SRS. Check backend.")