import streamlit as st
from resume_parser import extract_text_from_pdf
from job_recommender import recommend_jobs

st.set_page_config(page_title="AI Recruitment System", layout="wide")

st.title("🤖 Intelligent AI Recruitment & Job Matching System")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("📊 Job Match Results")
    recommendations = recommend_jobs(resume_text)

    for job, score in recommendations:
        st.progress(int(score))
        st.write(f"**{job}** — {score}% Match")
