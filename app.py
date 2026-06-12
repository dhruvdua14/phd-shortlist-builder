import streamlit as st
import json
from pipeline import ShortlistPipeline

st.set_page_config(page_title="PhD Shortlist Builder", layout="wide")
st.title("🎓 PhD Shortlist Builder Portal")

st.sidebar.header("Student Profile Attributes")
student_id = st.sidebar.text_input("Student Unique Identifier", "STU_2026_9941")
intake = st.sidebar.text_input("Target Intake Window", "Fall 2027")
interests = st.sidebar.text_area("Research Focus Domains", "Clinical Psychology\nPTSD Biomarkers\nTrauma Recovery Modalities")
countries = st.sidebar.multiselect("Geographic Constraints", ["GB", "CA", "US"], default=["GB", "CA"])
summary = st.sidebar.text_area("Intro Call Highlights", "Candidate wants to investigate clinical trauma recovery pathways.")

if st.sidebar.button("Execute Verification Pipeline"):
    interest_list = [line.strip() for line in interests.split("\n") if line.strip()]
    mock_payload = {
        "student_id": student_id,
        "education_history": [{"degree": "B.Sc. Psychology", "institution": "Delhi University", "grade": "9.2/10.0", "thesis_title": "Analysis of trauma timelines"}],
        "skills": ["Statistical Modeling"], "projects": ["Clinical Study"], "publications": [],
        "research_interests": interest_list, "target_countries": countries, "target_intake": intake,
        "intro_call_summary": summary, "raw_resume_text": "Resume text..."
    }
    with st.spinner("Processing pipeline layers..."):
        try:
            engine = ShortlistPipeline()
            result_output = engine.run_pipeline(mock_payload)
            st.success(f"Sourced {result_output.total_recommendations} valid entries!")
            st.json(result_output.model_dump_json())
        except Exception as err:
            st.error(f"Fault: {str(err)}")