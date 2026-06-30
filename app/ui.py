import os
import streamlit as st

try:
    from app.parser import extract_text
    from app.analyzer import analyze_resume
except ModuleNotFoundError:
    from parser import extract_text
    from analyzer import analyze_resume


UPLOAD_DIR = "uploads"

st.set_page_config(
    page_title="AI Resume & ATS Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume & ATS Analyzer")
st.write("Upload a resume and paste a job description to receive an ATS-style analysis.")

os.makedirs(UPLOAD_DIR, exist_ok=True)

uploaded_file = st.file_uploader(
    "Upload resume",
    type=["pdf", "docx", "txt"]
)

job_description = st.text_area(
    "Paste job description",
    height=250
)

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.warning("Please upload a resume first.")
    elif not job_description.strip():
        st.warning("Please paste a job description.")
    else:
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        with st.spinner("Extracting resume text..."):
            print("Extracting resume...")
            resume_text = extract_text(file_path)
            print("Resume extraction complete")

        if not resume_text.strip():
            st.error("Could not extract text from the uploaded resume.")
            st.stop()

        with st.spinner("Analyzing resume against job description..."):
            print("Starting ATS analysis...")
            result = analyze_resume(resume_text, job_description)
            print("ATS analysis complete")

        st.subheader("Match Score")
        st.metric(
            label="ATS Match Score",
            value=f"{result.get('match_score', 0)}%"
        )

        st.subheader("Summary")
        st.write(result.get("summary", ""))

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Strong Points")
            for item in result.get("strong_points", []):
                st.write(f"✅ {item}")

            st.subheader("Missing Skills")
            for item in result.get("missing_skills", []):
                st.write(f"⚠️ {item}")

        with col2:
            st.subheader("ATS Issues")
            for item in result.get("ats_issues", []):
                st.write(f"🔎 {item}")

            st.subheader("Improvement Suggestions")
            for item in result.get("improvement_suggestions", []):
                st.write(f"💡 {item}")

        st.subheader("Suggested Interview Questions")
        for question in result.get("interview_questions", []):
            st.write(f"❓ {question}")