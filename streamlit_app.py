import streamlit as st
import tempfile

from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from scoring import score_resume
from model import predict_role


st.title("AI Resume Analyzer")
st.subheader("Upload your resume to analyze skills and job role")


uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])


if uploaded_file is not None:

    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    st.success("Resume Uploaded Successfully")

    resume_text = extract_text_from_pdf(file_path)

    skills = extract_skills(resume_text)

    role = predict_role(resume_text)

    score, strengths, weaknesses = score_resume(resume_text, skills)


    st.header("Analysis Result")

    st.subheader("Predicted Job Role")
    st.write(role)


    st.subheader("Detected Skills")
    for skill in skills:
        st.write("✔", skill)


    st.subheader("Resume Score")
    st.write(score, "/10")


    st.subheader("Strengths")
    for s in strengths:
        st.write("✔", s)


    st.subheader("Weaknesses")
    for w in weaknesses:
        st.write("❌", w)