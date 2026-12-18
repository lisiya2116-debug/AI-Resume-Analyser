
import streamlit as st

from resume_parser import extract_resume_text
from analyser import analyse_resume

st.set_page_config(
    page_title="AI Resume Analyser",
    page_icon="📄"
)

st.title("📄 AI Resume Analyser")

st.write(
    "Upload your resume and analyse your job matching score."
)

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Enter Job Description"
)

if st.button("Analyse Resume"):

    if uploaded_file and job_description:

        resume_text = extract_resume_text(
            uploaded_file
        )

        score = analyse_resume(
            resume_text,
            job_description
        )

        st.success("Resume Analysed Successfully!")

        st.metric(
            "Resume Match Score",
            f"{score}%"
        )

    else:
        st.warning(
            "Please upload resume and enter job description."
        )
