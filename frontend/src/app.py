import streamlit as st
import requests

API_URL = "http://localhost:8000/api/analyze"

st.set_page_config(page_title="AI Medical Analyzer", layout="centered")

st.title("🩺 AI Medical Report Analyzer")

st.write("Upload a medical report (Image / PDF) or enter text symptoms.")

# INPUT TYPE SELECTION
option = st.radio(
    "Choose input type:",
    ["Text", "Image/PDF File"]
)

text_input = None
file = None

# TEXT INPUT
if option == "Text":
    text_input = st.text_area("Enter symptoms or report text")

# FILE INPUT
else:
    file = st.file_uploader("Upload report", type=["png", "jpg", "jpeg", "pdf"])

# SUBMIT BUTTON
if st.button("Analyze Report"):

    if not text_input and not file:
        st.error("Please provide input")
        st.stop()

    with st.spinner("Analyzing with AI..."):

        files = None
        data = {}

        # IF FILE
        if file:
            files = {"file": (file.name, file, file.type)}

        # IF TEXT
        if text_input:
            data["text_input"] = text_input

        response = requests.post(
            API_URL,
            files=files,
            data=data
        )

        if response.status_code == 200:
            result = response.json()

            st.success("Analysis Complete")

            st.subheader("📄 Extracted / Input Text")
            st.write(result.get("input_text", "N/A"))

            if result.get("xray_result"):
                st.subheader("🫁 X-Ray Analysis")
                st.json(result["xray_result"])

            st.subheader("🧠 AI Medical Insights")
            st.write(result["ai_analysis"])

        else:
            st.error("Error processing report")