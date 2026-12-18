import pandas as pd
import streamlit as st

from utils import extract_text, analyze, get_tips

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer & Job Match Scorer")
st.write("Upload your resume, paste a job description, and see how well you match.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Your Resume")
    file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])

with col2:
    st.subheader("2. Job Description")
    job_desc = st.text_area("Paste the job description here", height=220)

if st.button("Analyze Resume", type="primary"):
    if not file or not job_desc.strip():
        st.warning("Please upload a resume and paste a job description.")
        st.stop()

    resume_text = extract_text(file)
    if len(resume_text.strip()) < 50:
        st.error("Could not read text from this file. Try a text-based PDF.")
        st.stop()

    result = analyze(resume_text, job_desc)

    st.divider()
    st.header(f"Match Score: {result['score']}%")
    st.progress(result["score"] / 100)

    m1, m2, m3 = st.columns(3)
    m1.metric("Skill Match", f"{result['skill_score']}%")
    m2.metric("Keyword Similarity", f"{result['text_score']}%")
    m3.metric("Resume Words", result["word_count"])

    left, right = st.columns(2)
    with left:
        st.subheader("✅ Matched Skills")
        st.write(", ".join(result["matched"]) or "None found")
        st.subheader("➕ Extra Skills You Have")
        st.write(", ".join(result["extra"]) or "None")
    with right:
        st.subheader("❌ Missing Skills")
        st.write(", ".join(result["missing"]) or "Nothing missing!")
        st.subheader("📑 Resume Sections")
        for name, present in result["sections"].items():
            st.write(f"{'✅' if present else '❌'} {name}")

    st.subheader("📊 Your Skills by Category")
    chart_data = pd.DataFrame(
        {
            "Category": list(result["resume_skills_by_category"].keys()),
            "Skills": [len(v) for v in result["resume_skills_by_category"].values()],
        }
    )
    if not chart_data.empty:
        st.bar_chart(chart_data.set_index("Category"))

    st.subheader("💡 Improvement Tips")
    for tip in get_tips(result):
        st.info(tip)
