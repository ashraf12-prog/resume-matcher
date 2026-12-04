import streamlit as st

from matcher import match_resume

st.set_page_config(page_title="Resume Matcher", page_icon="📄", layout="wide")
st.title("📄 Resume Matcher")
st.write("Paste your resume and a job description to see how well they match and which keywords you're missing.")

left, right = st.columns(2)
resume = left.text_area("Your resume", height=300)
job = right.text_area("Job description", height=300)

if st.button("Analyze", type="primary"):
    if not resume.strip() or not job.strip():
        st.error("Please paste both your resume and the job description.")
    else:
        result = match_resume(resume, job)
        score = result["score"]
        st.metric("Match score", f"{score}%")
        st.progress(score / 100)

        if score >= 70:
            st.success("Strong match. Tailor a few lines and apply.")
        elif score >= 40:
            st.warning("Decent match. Add the missing keywords where they honestly apply.")
        else:
            st.error("Low match. Consider tailoring your resume to this job.")

        col_a, col_b = st.columns(2)
        col_a.subheader("✅ Matched keywords")
        col_a.write(", ".join(result["matched"]) or "None")
        col_b.subheader("❌ Missing keywords")
        col_b.write(", ".join(result["missing"]) or "None")
