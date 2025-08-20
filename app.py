import streamlit as st
from pypdf import PdfReader
from gemini_utils import setup_gemini, analyze_resume, compare_resumes

# Page Config
st.set_page_config(page_title="Resume Analyzer & Comparator", layout="centered")

# Custom Header
st.markdown("""
    <div style="text-align: center; padding: 10px;">
        <h1 style="color: #2E86C1;">📄 Digit Training Project</h1>
        <h3 style="color: #566573;">Resume Analyzer & Comparator</h3>
        <p style="font-size: 16px; color: #7D7D7D;">
            Made by: <strong>Sahib Preet Singh</strong> | Emp ID: <strong>DLI1402</strong>
        </p>
        <hr style="border: 1px solid #D5D8DC;">
    </div>
""", unsafe_allow_html=True)


# Tabs - Analyzer & Comparator
tab1, tab2 = st.tabs(["🔍 Resume Analyzer", "⚖️ Resume Comparator"])


# ------------------- TAB 1: Single Resume Analyzer -------------------
with tab1:
    st.markdown("### 📝 Job Description")
    job_description = st.text_area("Paste Job Description", height=200)

    st.markdown("### 📎 Upload Resume")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"], key="resume1")  
    emp_name = st.text_input("Enter Employee Name (for saving file)", placeholder="e.g. John_Doe")

    if st.button("🔍 Analyze Resume"):
        if uploaded_file and job_description and emp_name:
            # Extract Resume Text
            reader = PdfReader(uploaded_file)
            resume_text = "".join([page.extract_text() for page in reader.pages])

            # Run analysis
            with st.spinner("Analyzing resume..."):
                model = setup_gemini()
                result = analyze_resume(model, resume_text, job_description)

            # Show results
            st.markdown("### 🧠 Analysis Result")
            st.markdown(f"<div style='padding:15px; border-radius:10px'>{result}</div>", unsafe_allow_html=True)

            # Download as TXT
            file_name = f"{emp_name.replace(' ', '_')}_analysis.txt"
            st.download_button(
                label="📥 Download Analysis",
                data=result.encode("utf-8"),
                file_name=file_name,
                mime="text/plain"
            )
        else:
            st.warning("Please provide all inputs (Resume, JD, Employee Name).")


# ------------------- TAB 2: Resume Comparator -------------------
with tab2:
    st.markdown("### 📝 Job Description (Common for both candidates)")
    job_description_compare = st.text_area("Paste Job Description", height=200, key="jd_compare")

    st.markdown("### 📎 Upload Two Resumes")
    uploaded_file1 = st.file_uploader("Upload Resume 1 (PDF)", type=["pdf"], key="resume_comp1")
    uploaded_file2 = st.file_uploader("Upload Resume 2 (PDF)", type=["pdf"], key="resume_comp2")

    if st.button("⚖️ Compare Resumes"):
        if uploaded_file1 and uploaded_file2 and job_description_compare:
            # Extract text from resumes
            def extract_text(pdf_file):
                reader = PdfReader(pdf_file)
                return "".join([page.extract_text() for page in reader.pages])

            resume1_text = extract_text(uploaded_file1)
            resume2_text = extract_text(uploaded_file2)

            # Run comparison
            with st.spinner("Comparing resumes..."):
                model = setup_gemini()
                comparison_result = compare_resumes(model, resume1_text, resume2_text, job_description_compare)

            # Show results
            st.markdown("### ⚖️ Comparison Result")
            st.markdown(f"<div style='padding:15px; border-radius:10px;'>{comparison_result}</div>", unsafe_allow_html=True)

        else:
            st.warning("Please upload two resumes and enter Job Description.")
